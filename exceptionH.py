import os
import customtkinter as ctk
from PIL import Image, ImageDraw
from tkinter import filedialog


# --- Custom Exception Classes ---
class InventoryError(Exception):
    """Base exception for inventory operations."""
    pass

class InsufficientStockError(InventoryError):
    """Raised when stock is insufficient for a transaction."""
    pass

class ItemNotFoundError(InventoryError):
    """Raised when an item is not found in the inventory dictionary."""
    pass


# --- Palette Configuration ---
ctk.set_appearance_mode("Light")

THEME = {
    "bg_app": "#F8FAFC",          # Soft Slate Ice
    "card_bg": "#FFFFFF",         # Pure White
    "accent_teal": "#0D9488",     # Fresh Teal
    "accent_mint": "#10B981",     # Crisp Emerald Mint
    "accent_blue": "#3B82F6",     # Soft Sky Blue
    "accent_rose": "#F43F5E",     # Warm Coral Rose
    "text_dark": "#0F172A",       # Dark Slate
    "text_muted": "#64748B",      # Slate Muted
    "border_light": "#E2E8F0"     # Soft Border Outline
}


def create_placeholder_image(color, text):
    """Generates default images dynamically using PIL."""
    img = Image.new('RGB', (200, 150), color=color)
    draw = ImageDraw.Draw(img)
    draw.rectangle([10, 10, 190, 140], outline="white", width=2)
    return ctk.CTkImage(light_image=img, dark_image=img, size=(160, 110))


class CustomPastelInventoryApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # --- Window Setup ---
        self.title("🍃 FreshStock - Interactive Photo & Inventory Dashboard")
        self.geometry("1240x820")
        self.configure(fg_color=THEME["bg_app"])
        self.resizable(True, True)

        self.selected_image_path = None

        # Built-in Default Images
        self.default_images = {
            "tea": create_placeholder_image("#059669", "TEA"),
            "coffee": create_placeholder_image("#78350F", "COFFEE"),
            "mug": create_placeholder_image("#0284C7", "MUG"),
            "milk": create_placeholder_image("#9333EA", "MILK"),
            "generic": create_placeholder_image("#64748B", "ITEM")
        }

        # Inventory Data
        self.inventory = {
            "Matcha Latte Powder": {
                "price": 18.50, "quantity": 30, "category": "Pantry",
                "image": self.default_images["tea"]
            },
            "Cold Brew Concentrate": {
                "price": 14.00, "quantity": 3, "category": "Pantry",
                "image": self.default_images["coffee"]
            },
            "Ceramic Mug Set": {
                "price": 28.00, "quantity": 12, "category": "Home",
                "image": self.default_images["mug"]
            },
            "Oat Milk Pack": {
                "price": 4.50, "quantity": 0, "category": "Pantry",
                "image": self.default_images["milk"]
            },
        }

        self.total_revenue = 0.0

        # Build Panels
        self.create_header_ribbon()
        self.create_top_controls()
        self.create_grid_workspace()
        self.refresh_dashboard()

    def create_header_ribbon(self):
        """Top banner containing title and metric pills."""
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.pack(fill="x", padx=25, pady=(15, 10))

        title_box = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        title_box.pack(side="left")

        ctk.CTkLabel(
            title_box, text="🍃 FreshStock",
            font=ctk.CTkFont(size=24, weight="bold"), text_color=THEME["text_dark"]
        ).pack(anchor="w")
        ctk.CTkLabel(
            title_box, text="Visual Inventory System with Interactive Uploads",
            font=ctk.CTkFont(size=12), text_color=THEME["text_muted"]
        ).pack(anchor="w")

        self.metrics_container = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        self.metrics_container.pack(side="right")

    def create_top_controls(self):
        """Top control panel featuring dropdown selection and clickable photo upload."""
        self.control_bar = ctk.CTkFrame(
            self, fg_color=THEME["card_bg"], corner_radius=15,
            border_width=1, border_color=THEME["border_light"]
        )
        self.control_bar.pack(fill="x", padx=25, pady=(0, 15))

        # --- Left Half: Add / Update Item Form ---
        add_form = ctk.CTkFrame(self.control_bar, fg_color="transparent")
        add_form.pack(side="left", fill="x", expand=True, padx=15, pady=12)

        ctk.CTkLabel(
            add_form, text="Add or Select Existing Item",
            font=ctk.CTkFont(size=12, weight="bold"), text_color=THEME["accent_teal"]
        ).pack(anchor="w", pady=(0, 4))

        input_row1 = ctk.CTkFrame(add_form, fg_color="transparent")
        input_row1.pack(fill="x")

        # 1. Dropdown Option for Existing Items (with typing allowed for new items)
        self.name_dropdown = ctk.CTkComboBox(
            input_row1, values=list(self.inventory.keys()),
            width=170, fg_color="#F8FAFC", border_color=THEME["border_light"],
            command=self.on_item_select
        )
        self.name_dropdown.set("")
        self.name_dropdown.pack(side="left", padx=(0, 4))

        self.cat_entry = ctk.CTkEntry(input_row1, placeholder_text="Category", width=95, fg_color="#F8FAFC", border_color=THEME["border_light"])
        self.cat_entry.pack(side="left", padx=4)

        self.price_entry = ctk.CTkEntry(input_row1, placeholder_text="Price ($)", width=70, fg_color="#F8FAFC", border_color=THEME["border_light"])
        self.price_entry.pack(side="left", padx=4)

        self.qty_entry = ctk.CTkEntry(input_row1, placeholder_text="Qty", width=55, fg_color="#F8FAFC", border_color=THEME["border_light"])
        self.qty_entry.pack(side="left", padx=4)

        # 2. Clickable Image Logo Button
        self.img_upload_btn = ctk.CTkButton(
            input_row1, text="🖼️ Upload Pic", width=100,
            fg_color="#E2E8F0", hover_color="#CBD5E1", text_color=THEME["text_dark"],
            font=ctk.CTkFont(size=11, weight="bold"),
            command=self.browse_image
        )
        self.img_upload_btn.pack(side="left", padx=4)

        add_btn = ctk.CTkButton(
            input_row1, text="Save Item", width=75,
            font=ctk.CTkFont(weight="bold"),
            fg_color=THEME["accent_teal"], hover_color="#0F766E", text_color="#FFFFFF",
            command=self.add_or_update_product
        )
        add_btn.pack(side="left", padx=(4, 0))

        # --- Vertical Divider ---
        divider = ctk.CTkFrame(self.control_bar, fg_color=THEME["border_light"], width=1, height=45)
        divider.pack(side="left", fill="y", pady=10)

        # --- Right Half: POS Sell Form ---
        sell_form = ctk.CTkFrame(self.control_bar, fg_color="transparent")
        sell_form.pack(side="right", fill="x", expand=True, padx=15, pady=12)

        ctk.CTkLabel(
            sell_form, text="Point of Sale (POS)",
            font=ctk.CTkFont(size=12, weight="bold"), text_color=THEME["accent_mint"]
        ).pack(anchor="w", pady=(0, 4))

        input_row2 = ctk.CTkFrame(sell_form, fg_color="transparent")
        input_row2.pack(fill="x")

        # Dropdown for selecting item to sell
        self.sell_name_dropdown = ctk.CTkComboBox(
            input_row2, values=list(self.inventory.keys()),
            width=160, fg_color="#F8FAFC", border_color=THEME["border_light"]
        )
        self.sell_name_dropdown.set("")
        self.sell_name_dropdown.pack(side="left", padx=(0, 4))

        self.sell_qty_entry = ctk.CTkEntry(input_row2, placeholder_text="Units", width=60, fg_color="#F8FAFC", border_color=THEME["border_light"])
        self.sell_qty_entry.pack(side="left", padx=4)

        sell_btn = ctk.CTkButton(
            input_row2, text="Sell", width=60,
            font=ctk.CTkFont(weight="bold"),
            fg_color=THEME["accent_mint"], hover_color="#059669", text_color="#FFFFFF",
            command=self.sell_product
        )
        sell_btn.pack(side="left", padx=(4, 0))

        # Status Bar
        self.status_bar = ctk.CTkLabel(self, text="", font=ctk.CTkFont(size=12), text_color=THEME["text_muted"])
        self.status_bar.pack(anchor="w", padx=30, pady=(0, 5))

    def on_item_select(self, choice):
        """Auto-fills input fields when selecting an existing item from the dropdown."""
        if choice in self.inventory:
            details = self.inventory[choice]
            self.cat_entry.delete(0, 'end')
            self.cat_entry.insert(0, details["category"])

            self.price_entry.delete(0, 'end')
            self.price_entry.insert(0, str(details["price"]))

            self.qty_entry.delete(0, 'end')
            self.qty_entry.insert(0, str(details["quantity"]))

    def browse_image(self):
        """File picker dialog triggered by clicking the Photo Logo."""
        file_path = filedialog.askopenfilename(
            title="Select Product Image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.gif")]
        )
        if file_path:
            self.selected_image_path = file_path
            self.img_upload_btn.configure(text="✓ Pic Attached", fg_color="#D1FAE5")

    def create_grid_workspace(self):
        """Main scrollable area."""
        self.workspace = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.workspace.pack(fill="both", expand=True, padx=20, pady=(0, 15))

    def refresh_dashboard(self):
        """Refreshes options, stats, and product cards."""
        # 1. Update Dropdown Options with current items
        item_keys = list(self.inventory.keys())
        self.name_dropdown.configure(values=item_keys)
        self.sell_name_dropdown.configure(values=item_keys)

        # 2. Update Stats
        total_items = sum(d["quantity"] for d in self.inventory.values())
        total_val = sum(d["price"] * d["quantity"] for d in self.inventory.values())
        low_stock = sum(1 for d in self.inventory.values() if d["quantity"] <= 5)

        for w in self.metrics_container.winfo_children():
            w.destroy()

        self.create_metric_chip(self.metrics_container, "Total Units", str(total_items), "#CCFBF1", THEME["accent_teal"])
        self.create_metric_chip(self.metrics_container, "Stock Value", f"${total_val:,.2f}", "#DBEAFE", THEME["accent_blue"])
        self.create_metric_chip(self.metrics_container, "Revenue", f"${self.total_revenue:,.2f}", "#D1FAE5", THEME["accent_mint"])
        self.create_metric_chip(self.metrics_container, "Low Stock", str(low_stock), "#FFE4E6", THEME["accent_rose"])

        # 3. Render Cards
        for w in self.workspace.winfo_children():
            w.destroy()

        grid_frame = ctk.CTkFrame(self.workspace, fg_color="transparent")
        grid_frame.pack(fill="both", expand=True)

        cols = 3
        for idx, (name, details) in enumerate(self.inventory.items()):
            row = idx // cols
            col = idx % cols
            grid_frame.grid_columnconfigure(col, weight=1)
            self.render_card(grid_frame, name, details, row, col)

    def create_metric_chip(self, parent, label, value, bg_color, text_color):
        chip = ctk.CTkFrame(parent, fg_color=bg_color, corner_radius=20)
        chip.pack(side="left", padx=4)

        ctk.CTkLabel(chip, text=f"{label}: ", font=ctk.CTkFont(size=11), text_color=THEME["text_muted"]).pack(side="left", padx=(10, 2), pady=4)
        ctk.CTkLabel(chip, text=value, font=ctk.CTkFont(size=12, weight="bold"), text_color=text_color).pack(side="left", padx=(0, 10), pady=4)

    def render_card(self, parent, name, details, row, col):
        """Renders individual product card containing photo display."""
        price = details["price"]
        qty = details["quantity"]
        cat = details["category"]
        img_obj = details.get("image")

        card = ctk.CTkFrame(
            parent, fg_color=THEME["card_bg"], corner_radius=15,
            border_width=1, border_color=THEME["border_light"]
        )
        card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")

        top_row = ctk.CTkFrame(card, fg_color="transparent")
        top_row.pack(fill="x", padx=15, pady=(12, 4))

        ctk.CTkLabel(top_row, text=name, font=ctk.CTkFont(size=15, weight="bold"), text_color=THEME["text_dark"]).pack(side="left")

        cat_badge = ctk.CTkFrame(top_row, fg_color="#F1F5F9", corner_radius=6)
        cat_badge.pack(side="right")
        ctk.CTkLabel(cat_badge, text=cat, font=ctk.CTkFont(size=10, weight="bold"), text_color=THEME["text_muted"]).pack(padx=6, pady=2)

        # Photo Container (Clicking the photo also lets you edit the picture!)
        img_container = ctk.CTkFrame(card, fg_color="#F8FAFC", corner_radius=10, height=120)
        img_container.pack(fill="x", padx=15, pady=6)
        img_container.pack_propagate(False)

        if isinstance(img_obj, ctk.CTkImage):
            ctk.CTkLabel(img_container, text="", image=img_obj).pack(expand=True)
        elif isinstance(img_obj, str) and os.path.exists(img_obj):
            try:
                raw_img = Image.open(img_obj)
                ctk_img = ctk.CTkImage(light_image=raw_img, dark_image=raw_img, size=(160, 110))
                ctk.CTkLabel(img_container, text="", image=ctk_img).pack(expand=True)
            except Exception:
                ctk.CTkLabel(img_container, text="📷 Image Error", text_color=THEME["text_muted"]).pack(expand=True)
        else:
            ctk.CTkLabel(img_container, text="", image=self.default_images["generic"]).pack(expand=True)

        ctk.CTkLabel(card, text=f"${price:.2f}", font=ctk.CTkFont(size=18, weight="bold"), text_color=THEME["accent_teal"]).pack(anchor="w", padx=15, pady=(4, 4))

        footer = ctk.CTkFrame(card, fg_color="transparent")
        footer.pack(fill="x", padx=15, pady=(4, 12))

        if qty == 0:
            status_text, bg_c, fg_c = "Out of Stock", "#FFE4E6", THEME["accent_rose"]
        elif qty <= 5:
            status_text, bg_c, fg_c = f"Low ({qty})", "#FEF3C7", "#D97706"
        else:
            status_text, bg_c, fg_c = f"In Stock ({qty})", "#D1FAE5", THEME["accent_mint"]

        badge = ctk.CTkFrame(footer, fg_color=bg_c, corner_radius=12)
        badge.pack(side="left")
        ctk.CTkLabel(badge, text=status_text, font=ctk.CTkFont(size=11, weight="bold"), text_color=fg_c).pack(padx=10, pady=3)

        del_btn = ctk.CTkButton(
            footer, text="Delete", width=55, height=24,
            fg_color="transparent", hover_color="#FFE4E6", text_color=THEME["accent_rose"],
            font=ctk.CTkFont(size=11, weight="bold"),
            command=lambda n=name: self.delete_product(n)
        )
        del_btn.pack(side="right")

    def add_or_update_product(self):
        """Processes form inputs (Add new or Update selected)."""
        name = self.name_dropdown.get().strip().title()
        cat = self.cat_entry.get().strip().title() or "General"
        price_str = self.price_entry.get().strip()
        qty_str = self.qty_entry.get().strip()

        try:
            if not name or not price_str or not qty_str:
                raise InventoryError("All entry fields are required")

            price = float(price_str)
            qty = int(qty_str)

            if price < 0 or qty < 0:
                raise ValueError

            img_to_assign = self.selected_image_path if self.selected_image_path else self.default_images["generic"]

            if name in self.inventory:
                self.inventory[name]["price"] = price
                self.inventory[name]["quantity"] += qty
                self.inventory[name]["category"] = cat
                if self.selected_image_path:
                    self.inventory[name]["image"] = img_to_assign
                msg = f"✓ Updated existing item '{name}'"
            else:
                self.inventory[name] = {
                    "price": price,
                    "quantity": qty,
                    "category": cat,
                    "image": img_to_assign
                }
                msg = f"✓ Added new item '{name}'"

            # Reset Form
            self.name_dropdown.set("")
            self.cat_entry.delete(0, 'end')
            self.price_entry.delete(0, 'end')
            self.qty_entry.delete(0, 'end')
            self.selected_image_path = None
            self.img_upload_btn.configure(text="🖼️ Upload Pic", fg_color="#E2E8F0")

            self.status_bar.configure(text=msg, text_color=THEME["accent_mint"])
            self.refresh_dashboard()

        except InventoryError as e:
            self.status_bar.configure(text=f"⚠️ {str(e)}", text_color=THEME["accent_rose"])
        except ValueError:
            self.status_bar.configure(text="⚠️ Enter valid numerical values for Price and Quantity", text_color=THEME["accent_rose"])

    def sell_product(self):
        """Executes point of sale logic."""
        name = self.sell_name_dropdown.get().strip().title()
        qty_str = self.sell_qty_entry.get().strip()

        try:
            if name not in self.inventory:
                raise ItemNotFoundError(f"Item '{name}' was not found")

            qty_to_sell = int(qty_str)
            avail = self.inventory[name]["quantity"]

            if qty_to_sell <= 0:
                raise ValueError

            if qty_to_sell > avail:
                raise InsufficientStockError(f"Insufficient stock for '{name}' (Available: {avail})")

            self.inventory[name]["quantity"] -= qty_to_sell
            sale_val = qty_to_sell * self.inventory[name]["price"]
            self.total_revenue += sale_val

            self.sell_name_dropdown.set("")
            self.sell_qty_entry.delete(0, 'end')

            self.status_bar.configure(text=f"✓ Sold {qty_to_sell}x {name} (${sale_val:.2f})", text_color=THEME["accent_mint"])
            self.refresh_dashboard()

        except ItemNotFoundError as e:
            self.status_bar.configure(text=f"⚠️ {str(e)}", text_color=THEME["accent_rose"])
        except InsufficientStockError as e:
            self.status_bar.configure(text=f"⚠️ {str(e)}", text_color=THEME["accent_rose"])
        except ValueError:
            self.status_bar.configure(text="⚠️ Enter a valid sales quantity > 0", text_color=THEME["accent_rose"])

    def delete_product(self, name):
        if name in self.inventory:
            del self.inventory[name]
            self.status_bar.configure(text=f"Removed '{name}' from inventory", text_color=THEME["text_muted"])
            self.refresh_dashboard()


if __name__ == "__main__":
    app = CustomPastelInventoryApp()
    app.mainloop()