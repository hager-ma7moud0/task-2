#Hager mahmoud 
import tkinter as tk
from tkinter import ttk, messagebox

MENU = {
    "قهوة اسبريسو": 20,
    "Matcha coconut": 160,
    "كابتشينو": 28,
    "هوت شوكليت": 150,
    "شاي": 12,
    "كرواسون": 18,
    "سندويتش": 40,
}

class RTXCafeApp:
    def __init__(self, root):
        self.root = root
        root.title("RTX Cafe")
        root.geometry("900x550")
        root.resizable(False, False)

        style = ttk.Style()
        style.configure('TButton', font=('Segoe UI', 11), padding=6)
        style.configure('TLabel', font=('Segoe UI', 12))

        header = ttk.Frame(root, padding=10)
        header.pack(fill='x')
        ttk.Label(header, text='RTX Cafe', font=('Segoe UI', 24, 'bold')).pack(side='left')
        ttk.Label(header, text='أهلاً بيك في كافيه RTX', font=('Segoe UI', 12)).pack(side='right')

        main = ttk.Frame(root, padding=10)
        main.pack(fill='both', expand=True)

        sidebar = ttk.Frame(main, width=200)
        sidebar.pack(side='left', fill='y')

        btn_menu = ttk.Button(sidebar, text='القائمة', command=self.show_menu)
        btn_order = ttk.Button(sidebar, text='فتح طلب جديد', command=self.open_order_window)
        btn_pay = ttk.Button(sidebar, text='الدفع', command=self.open_payment_window)
        btn_admin = ttk.Button(sidebar, text='ادمن', command=self.open_admin)
        btn_about = ttk.Button(sidebar, text='عن الكافيه', command=self.about)
        btn_exit = ttk.Button(sidebar, text='خروج', command=root.quit)

        for w in (btn_menu, btn_order, btn_pay, btn_admin, btn_about, btn_exit):
            w.pack(fill='x', pady=6, padx=6)

        self.content = ttk.Frame(main)
        self.content.pack(side='left', fill='both', expand=True, padx=10)

        self.show_welcome()

        self.current_order = {item: 0 for item in MENU}

    def clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()

    def show_welcome(self):
        self.clear_content()
        ttk.Label(self.content, text='مرحباً! اختر من الشريط على الشمال او افتح طلب جديد', font=('Segoe UI', 14)).pack(pady=20)

    def show_menu(self):
        self.clear_content()
        ttk.Label(self.content, text='قائمة الأصناف', font=('Segoe UI', 16, 'bold')).pack(pady=10)
        frame = ttk.Frame(self.content)
        frame.pack(padx=10, pady=10, fill='both')

        for name, price in MENU.items():
            row = ttk.Frame(frame)
            row.pack(fill='x', pady=4)
            ttk.Label(row, text=name, width=30).pack(side='left')
            ttk.Label(row, text=f'{price} جنيه').pack(side='left')

    def open_order_window(self):
        order_win = tk.Toplevel(self.root)
        order_win.title('طلب جديد - RTX Cafe')
        order_win.geometry('520x520')

        ttk.Label(order_win, text='اختار الكميات ثم اضغط حساب الاجمالي', font=('Segoe UI', 13)).pack(pady=8)

        items_frame = ttk.Frame(order_win)
        items_frame.pack(fill='both', expand=True, padx=10, pady=6)

        qty_vars = {}

        for name, price in MENU.items():
            r = ttk.Frame(items_frame)
            r.pack(fill='x', pady=3)
            ttk.Label(r, text=name, width=25).pack(side='left')
            ttk.Label(r, text=f'{price} ج').pack(side='left', padx=(0,10))
            var = tk.IntVar(value=0)
            spin = ttk.Spinbox(r, from_=0, to=20, textvariable=var, width=5)
            spin.pack(side='left')
            qty_vars[name] = var

        result_label = ttk.Label(order_win, text='الاجمالي: 0 جنيه', font=('Segoe UI', 12, 'bold'))
        result_label.pack(pady=8)

        def calc_total():
            total = 0
            for item, var in qty_vars.items():
                q = var.get()
                total += q * MENU[item]
                self.current_order[item] = q
            result_label.config(text=f'الاجمالي: {total} جنيه')

        def confirm_order():
            total = sum(self.current_order[item] * MENU[item] for item in MENU)
            if total == 0:
                messagebox.showwarning('تحذير', 'الطلب فاضي!')
                return
            messagebox.showinfo('تم', f'تم حفظ الطلب\nالاجمالي: {total} جنيه')
            order_win.destroy()

        btn_frame = ttk.Frame(order_win)
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text='احسب الاجمالي', command=calc_total).pack(side='left', padx=6)
        ttk.Button(btn_frame, text='تأكيد الطلب', command=confirm_order).pack(side='left', padx=6)
        ttk.Button(btn_frame, text='الغاء', command=order_win.destroy).pack(side='left', padx=6)

    def open_payment_window(self):
        total = sum(self.current_order[item] * MENU[item] for item in MENU)
        pay_win = tk.Toplevel(self.root)
        pay_win.title('الدفع - RTX Cafe')
        pay_win.geometry('380x220')

        ttk.Label(pay_win, text=f'اجمالي الطلب الحالي: {total} جنيه', font=('Segoe UI', 13)).pack(pady=10)

        ttk.Label(pay_win, text='المبلغ المدفوع').pack(pady=(6,0))
        paid_var = tk.DoubleVar(value=0.0)
        paid_entry = ttk.Entry(pay_win, textvariable=paid_var)
        paid_entry.pack()

        def process_payment():
            paid = paid_var.get()
            if paid < total:
                messagebox.showerror('خطأ', 'المبلغ المدفوع اقل من الاجمالي')
                return
            change = paid - total
            messagebox.showinfo('تم الدفع', f'تم الدفع بنجاح. الباقي: {change:.2f} جنيه')
            self.current_order = {item: 0 for item in MENU}
            pay_win.destroy()

        ttk.Button(pay_win, text='اتمام الدفع', command=process_payment).pack(pady=12)
        ttk.Button(pay_win, text='الغاء', command=pay_win.destroy).pack()

    def open_admin(self):
        admin_win = tk.Toplevel(self.root)
        admin_win.title('لوحة الادمن')
        admin_win.geometry('360x180')

        ttk.Label(admin_win, text='ادخل كلمة السر للوصول للادمن').pack(pady=8)
        pw_var = tk.StringVar()
        ttk.Entry(admin_win, textvariable=pw_var, show='*').pack()

        def try_pw():
            if pw_var.get() == 'admin123':
                messagebox.showinfo('مرحبا', 'تم دخول وضع الادمن')
                messagebox.showinfo('مبيعات', 'مجموع الطلبات: (مثال) 5 طلبات\nاجمالي مبيعات: 350 جنيه')
                admin_win.destroy()
            else:
                messagebox.showerror('خطأ', 'كلمة المرور غير صحيحة')

        ttk.Button(admin_win, text='دخول', command=try_pw).pack(pady=8)
        ttk.Button(admin_win, text='الغاء', command=admin_win.destroy).pack()

    def about(self):
        messagebox.showinfo('عن RTX Cafe', 'RTX Cafe\nواجهة بسيطة ببايثون (Tkinter)\nصممت علشان تكون مثال سريع للـ GUI')


if __name__ == '__main__':
    root = tk.Tk()
    app = RTXCafeApp(root)
    root.mainloop()