#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, messagebox
import json
import csv
import os
import random
import threading
from datetime import datetime

CURRENT_USER = None
ALL_USERS = []
ALL_ORDERS = []
ALL_TRAINS = []

CITIES = ['北京', '上海', '广州', '深圳', '杭州', '南京', '武汉', '长沙']

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BG_COLOR = '#e8eef5'
HEADER_BG = '#1e7fd9'
HEADER_FG = '#ffffff'
BTN_PRIMARY_BG = '#1e7fd9'
BTN_PRIMARY_FG = '#ffffff'
BTN_HOVER_BG = '#1669b8'

def load_users():
    global ALL_USERS
    file_path = os.path.join(BASE_DIR, 'users_data.json')
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8-sig') as f:
                ALL_USERS = json.load(f)
        except:
            ALL_USERS = []
    else:
        ALL_USERS = []

def save_users():
    file_path = os.path.join(BASE_DIR, 'users_data.json')
    try:
        with open(file_path, 'w', encoding='utf-8-sig') as f:
            json.dump(ALL_USERS, f, ensure_ascii=False, indent=2)
        return True
    except:
        return False

def load_orders():
    global ALL_ORDERS
    file_path = os.path.join(BASE_DIR, 'orders_data.json')
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8-sig') as f:
                ALL_ORDERS = json.load(f)
        except:
            ALL_ORDERS = []
    else:
        ALL_ORDERS = []

def save_orders():
    file_path = os.path.join(BASE_DIR, 'orders_data.json')
    try:
        with open(file_path, 'w', encoding='utf-8-sig') as f:
            json.dump(ALL_ORDERS, f, ensure_ascii=False, indent=2)
        return True
    except:
        return False

def load_trains():
    global ALL_TRAINS
    file_path = os.path.join(BASE_DIR, 'trains.csv')
    if os.path.exists(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                ALL_TRAINS = [dict(row) for row in reader]
            for train in ALL_TRAINS:
                train['price'] = float(train['price'])
                train['seats'] = int(train['seats'])
        except:
            generate_trains()
    else:
        generate_trains()

def generate_trains():
    global ALL_TRAINS
    ALL_TRAINS = []
    for i in range(1001, 1151):
        train_no = f'G{i}'
        departure_city = random.choice(CITIES)
        arrival_city = random.choice([c for c in CITIES if c != departure_city])
        hour = random.randint(6, 20)
        minute = random.randint(0, 59)
        departure_time = f'{hour:02d}:{minute:02d}'
        price = round(random.uniform(100, 1500), 2)
        seats = random.randint(50, 500)
        ALL_TRAINS.append({
            'train_no': train_no,
            'departure': departure_city,
            'arrival': arrival_city,
            'time': departure_time,
            'price': price,
            'seats': seats
        })
    save_trains()

def save_trains():
    file_path = os.path.join(BASE_DIR, 'trains.csv')
    try:
        with open(file_path, 'w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=['train_no', 'departure', 'arrival', 'time', 'price', 'seats'])
            writer.writeheader()
            for train in ALL_TRAINS:
                writer.writerow({
                    'train_no': train['train_no'],
                    'departure': train['departure'],
                    'arrival': train['arrival'],
                    'time': train['time'],
                    'price': str(train['price']),
                    'seats': str(train['seats'])
                })
        return True
    except PermissionError:
        return False
    except:
        return False

def center_window(root, width, height):
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    root.geometry(f'{width}x{height}+{x}+{y}')

def clear_root(root):
    for widget in root.winfo_children():
        widget.destroy()

class StyledButton(tk.Button):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.configure(
            bg=BTN_PRIMARY_BG,
            fg=BTN_PRIMARY_FG,
            activebackground=BTN_HOVER_BG,
            activeforeground=BTN_PRIMARY_FG,
            relief=tk.FLAT,
            cursor='hand2',
            font=('微软雅黑', 10),
            padx=20,
            pady=8
        )

def run_in_thread(func, callback=None):
    def wrapper():
        result = func()
        if callback:
            if result is None:
                callback()
            else:
                callback(result)
    t = threading.Thread(target=wrapper, daemon=True)
    t.start()

def show_home(root):
    clear_root(root)
    root.configure(bg=BG_COLOR)
    
    header = tk.Frame(root, bg=HEADER_BG, height=80)
    header.pack(fill='x')
    header.pack_propagate(False)
    
    title = tk.Label(header, text='🚄 Mini-12306 铁路购票系统', font=('微软雅黑', 22, 'bold'),
                     bg=HEADER_BG, fg=HEADER_FG)
    title.pack(pady=20)
    
    main_frame = tk.Frame(root, bg=BG_COLOR)
    main_frame.pack(fill='both', expand=True, padx=50, pady=40)
    
    subtitle = tk.Label(main_frame, text='中国铁路客户服务中心', font=('微软雅黑', 14),
                       bg=BG_COLOR, fg='#666666')
    subtitle.pack(pady=20)
    
    btn_frame = tk.Frame(main_frame, bg=BG_COLOR)
    btn_frame.pack(pady=30)
    
    StyledButton(btn_frame, text='登 录', command=lambda: show_login(root)).pack(side='left', padx=20, ipady=5)
    StyledButton(btn_frame, text='注 册', command=lambda: show_register(root)).pack(side='left', padx=20, ipady=5)

def show_register(root):
    clear_root(root)
    root.configure(bg=BG_COLOR)
    
    header = tk.Frame(root, bg=HEADER_BG, height=60)
    header.pack(fill='x')
    
    title = tk.Label(header, text='用户注册', font=('微软雅黑', 18, 'bold'),
                     bg=HEADER_BG, fg=HEADER_FG)
    title.pack(pady=15)
    
    main_frame = tk.Frame(root, bg=BG_COLOR)
    main_frame.pack(fill='both', expand=True, padx=50, pady=30)
    
    form_frame = tk.Frame(main_frame, bg=BG_COLOR)
    form_frame.pack(pady=20)
    
    tk.Label(form_frame, text='身份证号:', font=('微软雅黑', 11), bg=BG_COLOR, fg='#333333').grid(row=0, column=0, sticky='e', pady=12, padx=10)
    reg_id = ttk.Entry(form_frame, width=30, font=('微软雅黑', 10))
    reg_id.grid(row=0, column=1, pady=12, padx=10)
    
    tk.Label(form_frame, text='账号:', font=('微软雅黑', 11), bg=BG_COLOR, fg='#333333').grid(row=1, column=0, sticky='e', pady=12, padx=10)
    reg_user = ttk.Entry(form_frame, width=30, font=('微软雅黑', 10))
    reg_user.grid(row=1, column=1, pady=12, padx=10)
    
    tk.Label(form_frame, text='密码:', font=('微软雅黑', 11), bg=BG_COLOR, fg='#333333').grid(row=2, column=0, sticky='e', pady=12, padx=10)
    reg_pwd = ttk.Entry(form_frame, show='*', width=30, font=('微软雅黑', 10))
    reg_pwd.grid(row=2, column=1, pady=12, padx=10)
    
    def do_register():
        id_card = reg_id.get().strip()
        username = reg_user.get().strip()
        password = reg_pwd.get().strip()
        
        if not id_card or not username or not password:
            messagebox.showwarning('警告', '请填写完整信息')
            return
        if len(id_card) != 18:
            messagebox.showwarning('警告', '身份证号必须为18位')
            return
        for user in ALL_USERS:
            if user['id_card'] == id_card:
                messagebox.showwarning('警告', '该身份证号已注册')
                return
            if user['username'] == username:
                messagebox.showwarning('警告', '该账号已存在')
                return
        
        ALL_USERS.append({'id_card': id_card, 'username': username, 'password': password})
        def save_and_show():
            if save_users():
                messagebox.showinfo('成功', '注册成功，请登录')
                show_login(root)
            else:
                messagebox.showerror('错误', '注册失败')
        run_in_thread(save_users, save_and_show)
    
    btn_frame = tk.Frame(main_frame, bg=BG_COLOR)
    btn_frame.pack(pady=20)
    
    StyledButton(btn_frame, text='确 认 注 册', command=do_register).pack(side='left', padx=15, ipady=3)
    StyledButton(btn_frame, text='返 回', command=lambda: show_home(root)).pack(side='left', padx=15, ipady=3)

def show_login(root):
    clear_root(root)
    root.configure(bg=BG_COLOR)
    
    header = tk.Frame(root, bg=HEADER_BG, height=60)
    header.pack(fill='x')
    
    title = tk.Label(header, text='用户登录', font=('微软雅黑', 18, 'bold'),
                     bg=HEADER_BG, fg=HEADER_FG)
    title.pack(pady=15)
    
    main_frame = tk.Frame(root, bg=BG_COLOR)
    main_frame.pack(fill='both', expand=True, padx=50, pady=30)
    
    form_frame = tk.Frame(main_frame, bg=BG_COLOR)
    form_frame.pack(pady=20)
    
    tk.Label(form_frame, text='身份证号:', font=('微软雅黑', 11), bg=BG_COLOR, fg='#333333').grid(row=0, column=0, sticky='e', pady=12, padx=10)
    log_id = ttk.Entry(form_frame, width=30, font=('微软雅黑', 10))
    log_id.grid(row=0, column=1, pady=12, padx=10)
    
    tk.Label(form_frame, text='密码:', font=('微软雅黑', 11), bg=BG_COLOR, fg='#333333').grid(row=1, column=0, sticky='e', pady=12, padx=10)
    log_pwd = ttk.Entry(form_frame, show='*', width=30, font=('微软雅黑', 10))
    log_pwd.grid(row=1, column=1, pady=12, padx=10)
    
    def do_login():
        global CURRENT_USER
        id_card = log_id.get().strip()
        password = log_pwd.get().strip()
        
        if not id_card or not password:
            messagebox.showwarning('警告', '请填写完整信息')
            return
        
        for user in ALL_USERS:
            if user['id_card'] == id_card and user['password'] == password:
                CURRENT_USER = user
                messagebox.showinfo('成功', f'欢迎, {user["username"]}')
                show_main(root)
                return
        
        messagebox.showerror('错误', '身份证号或密码错误')
    
    btn_frame = tk.Frame(main_frame, bg=BG_COLOR)
    btn_frame.pack(pady=20)
    
    StyledButton(btn_frame, text='登 录', command=do_login).pack(side='left', padx=15, ipady=3)
    StyledButton(btn_frame, text='返 回', command=lambda: show_home(root)).pack(side='left', padx=15, ipady=3)

def show_main(root):
    clear_root(root)
    root.configure(bg=BG_COLOR)
    
    header = tk.Frame(root, bg=HEADER_BG, height=60)
    header.pack(fill='x')
    
    title = tk.Label(header, text='主菜单', font=('微软雅黑', 18, 'bold'),
                     bg=HEADER_BG, fg=HEADER_FG)
    title.pack(pady=15)
    
    main_frame = tk.Frame(root, bg=BG_COLOR)
    main_frame.pack(fill='both', expand=True, padx=50, pady=40)
    
    welcome = tk.Label(main_frame, text=f'欢迎使用 Mini-12306', font=('微软雅黑', 20, 'bold'),
                      bg=BG_COLOR, fg=HEADER_BG)
    welcome.pack(pady=20)
    
    user_label = tk.Label(main_frame, text=f'当前用户: {CURRENT_USER["username"]}', font=('微软雅黑', 12),
                         bg=BG_COLOR, fg='#666666')
    user_label.pack(pady=10)
    
    btn_frame = tk.Frame(main_frame, bg=BG_COLOR)
    btn_frame.pack(pady=30)
    
    StyledButton(btn_frame, text='🚄 车次查询', width=20, command=lambda: show_query(root)).pack(pady=8, ipady=4)
    StyledButton(btn_frame, text='🎫 在线购票', width=20, command=lambda: show_buy(root)).pack(pady=8, ipady=4)
    StyledButton(btn_frame, text='📋 我的订单', width=20, command=lambda: show_orders(root)).pack(pady=8, ipady=4)
    
    def do_logout():
        global CURRENT_USER
        CURRENT_USER = None
        messagebox.showinfo('提示', '已退出登录')
        show_home(root)
    
    logout_btn = tk.Button(btn_frame, text='退出登录', font=('微软雅黑', 10),
                           bg='#dc3545', fg='#ffffff', activebackground='#c82333', activeforeground='#ffffff',
                           relief=tk.FLAT, cursor='hand2', padx=20, pady=8, command=do_logout)
    logout_btn.pack(pady=15, ipady=4)

def show_query(root):
    clear_root(root)
    root.configure(bg=BG_COLOR)
    
    header = tk.Frame(root, bg=HEADER_BG, height=60)
    header.pack(fill='x')
    
    title = tk.Label(header, text='🚄 车次查询', font=('微软雅黑', 18, 'bold'),
                     bg=HEADER_BG, fg=HEADER_FG)
    title.pack(pady=15)
    
    main_frame = tk.Frame(root, bg=BG_COLOR)
    main_frame.pack(fill='both', expand=True, padx=20, pady=15)
    
    search_frame = tk.Frame(main_frame, bg=BG_COLOR)
    search_frame.pack(fill='x', pady=10)
    
    tk.Label(search_frame, text='出发站:', font=('微软雅黑', 10), bg=BG_COLOR, fg='#333333').grid(row=0, column=0, padx=5, pady=5)
    q_dep = ttk.Combobox(search_frame, values=CITIES, width=12, font=('微软雅黑', 10))
    q_dep.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(search_frame, text='到达站:', font=('微软雅黑', 10), bg=BG_COLOR, fg='#333333').grid(row=0, column=2, padx=5, pady=5)
    q_arr = ttk.Combobox(search_frame, values=CITIES, width=12, font=('微软雅黑', 10))
    q_arr.grid(row=0, column=3, padx=5, pady=5)
    
    tree_frame = tk.Frame(main_frame, bg='#ffffff')
    tree_frame.pack(fill='both', expand=True, pady=10)
    
    style = ttk.Style()
    style.configure('Treeview', background='#ffffff', foreground='#333333', rowheight=28, fieldbackground='#ffffff')
    style.configure('Treeview.Heading', background=HEADER_BG, foreground=HEADER_FG, font=('微软雅黑', 10, 'bold'))
    
    q_tree = ttk.Treeview(tree_frame, columns=('no','dep','arr','time','price','seats'), show='headings')
    q_tree.heading('no', text='车次')
    q_tree.heading('dep', text='出发站')
    q_tree.heading('arr', text='到达站')
    q_tree.heading('time', text='发车时间')
    q_tree.heading('price', text='票价(元)')
    q_tree.heading('seats', text='余票')
    
    q_tree.column('no', width=80, anchor='center')
    q_tree.column('dep', width=100, anchor='center')
    q_tree.column('arr', width=100, anchor='center')
    q_tree.column('time', width=100, anchor='center')
    q_tree.column('price', width=100, anchor='center')
    q_tree.column('seats', width=80, anchor='center')
    
    vsb = ttk.Scrollbar(tree_frame, orient='vertical', command=q_tree.yview)
    q_tree.configure(yscrollcommand=vsb.set)
    
    q_tree.pack(side='left', fill='both', expand=True)
    vsb.pack(side='right', fill='y')
    
    def do_query():
        dep = q_dep.get().strip()
        arr = q_arr.get().strip()
        
        for item in q_tree.get_children():
            q_tree.delete(item)
        
        for train in ALL_TRAINS:
            if (not dep or train['departure'] == dep) and (not arr or train['arrival'] == arr):
                q_tree.insert('', 'end', values=(
                    train['train_no'], train['departure'], train['arrival'],
                    train['time'], f'{train["price"]:.2f}', train['seats']
                ))
    
    StyledButton(search_frame, text='查 询', width=10, command=do_query).grid(row=0, column=4, padx=15, pady=5)
    
    do_query()
    
    StyledButton(main_frame, text='返 回', width=12, command=lambda: show_main(root)).pack(pady=10, ipady=3)

def show_buy(root):
    clear_root(root)
    root.configure(bg=BG_COLOR)
    
    header = tk.Frame(root, bg=HEADER_BG, height=60)
    header.pack(fill='x')
    
    title = tk.Label(header, text='🎫 在线购票', font=('微软雅黑', 18, 'bold'),
                     bg=HEADER_BG, fg=HEADER_FG)
    title.pack(pady=15)
    
    main_frame = tk.Frame(root, bg=BG_COLOR)
    main_frame.pack(fill='both', expand=True, padx=20, pady=15)
    
    search_frame = tk.Frame(main_frame, bg=BG_COLOR)
    search_frame.pack(fill='x', pady=10)
    
    tk.Label(search_frame, text='出发站:', font=('微软雅黑', 10), bg=BG_COLOR, fg='#333333').grid(row=0, column=0, padx=5, pady=5)
    b_dep = ttk.Combobox(search_frame, values=CITIES, width=12, font=('微软雅黑', 10))
    b_dep.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(search_frame, text='到达站:', font=('微软雅黑', 10), bg=BG_COLOR, fg='#333333').grid(row=0, column=2, padx=5, pady=5)
    b_arr = ttk.Combobox(search_frame, values=CITIES, width=12, font=('微软雅黑', 10))
    b_arr.grid(row=0, column=3, padx=5, pady=5)
    
    tree_frame = tk.Frame(main_frame, bg='#ffffff')
    tree_frame.pack(fill='both', expand=True, pady=10)
    
    style = ttk.Style()
    style.configure('Treeview', background='#ffffff', foreground='#333333', rowheight=28, fieldbackground='#ffffff')
    style.configure('Treeview.Heading', background=HEADER_BG, foreground=HEADER_FG, font=('微软雅黑', 10, 'bold'))
    
    b_tree = ttk.Treeview(tree_frame, columns=('no','dep','arr','time','price','seats'), show='headings')
    b_tree.heading('no', text='车次')
    b_tree.heading('dep', text='出发站')
    b_tree.heading('arr', text='到达站')
    b_tree.heading('time', text='发车时间')
    b_tree.heading('price', text='票价(元)')
    b_tree.heading('seats', text='余票')
    
    b_tree.column('no', width=80, anchor='center')
    b_tree.column('dep', width=100, anchor='center')
    b_tree.column('arr', width=100, anchor='center')
    b_tree.column('time', width=100, anchor='center')
    b_tree.column('price', width=100, anchor='center')
    b_tree.column('seats', width=80, anchor='center')
    
    vsb = ttk.Scrollbar(tree_frame, orient='vertical', command=b_tree.yview)
    b_tree.configure(yscrollcommand=vsb.set)
    
    b_tree.pack(side='left', fill='both', expand=True)
    vsb.pack(side='right', fill='y')
    
    def do_buy_query():
        dep = b_dep.get().strip()
        arr = b_arr.get().strip()
        
        for item in b_tree.get_children():
            b_tree.delete(item)
        
        for train in ALL_TRAINS:
            if (not dep or train['departure'] == dep) and (not arr or train['arrival'] == arr) and train['seats'] > 0:
                b_tree.insert('', 'end', values=(
                    train['train_no'], train['departure'], train['arrival'],
                    train['time'], f'{train["price"]:.2f}', train['seats']
                ))
    
    def do_buy():
        global CURRENT_USER
        selected = b_tree.selection()
        if not selected:
            messagebox.showwarning('警告', '请选择要购买的车次')
            return
        
        item = b_tree.item(selected[0])
        train_no = item['values'][0]
        
        for train in ALL_TRAINS:
            if train['train_no'] == train_no:
                if train['seats'] <= 0:
                    messagebox.showwarning('警告', '该车次已无余票')
                    return
                
                train['seats'] -= 1
                order_id = f"ORD{datetime.now().strftime('%Y%m%d%H%M%S')}{random.randint(1000,9999)}"
                order = {
                    'order_id': order_id,
                    'user_id': CURRENT_USER['id_card'],
                    'train_no': train_no,
                    'departure': train['departure'],
                    'arrival': train['arrival'],
                    'time': train['time'],
                    'price': train['price'],
                    'status': '已购票',
                    'create_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
                ALL_ORDERS.append(order)
                
                def save_data():
                    save_trains()
                    save_orders()
                
                def after_save():
                    messagebox.showinfo('成功', f'购票成功!\n订单号: {order_id}')
                    do_buy_query()
                
                run_in_thread(save_data, after_save)
                return
    
    StyledButton(search_frame, text='查 询', width=10, command=do_buy_query).grid(row=0, column=4, padx=15, pady=5)
    
    do_buy_query()
    
    btn_frame = tk.Frame(main_frame, bg=BG_COLOR)
    btn_frame.pack(pady=10)
    StyledButton(btn_frame, text='购 买', width=12, command=do_buy).pack(side='left', padx=10, ipady=3)
    StyledButton(btn_frame, text='返 回', width=12, command=lambda: show_main(root)).pack(side='left', padx=10, ipady=3)

def show_orders(root):
    clear_root(root)
    root.configure(bg=BG_COLOR)
    
    header = tk.Frame(root, bg=HEADER_BG, height=60)
    header.pack(fill='x')
    
    title = tk.Label(header, text='📋 我的订单', font=('微软雅黑', 18, 'bold'),
                     bg=HEADER_BG, fg=HEADER_FG)
    title.pack(pady=15)
    
    main_frame = tk.Frame(root, bg=BG_COLOR)
    main_frame.pack(fill='both', expand=True, padx=20, pady=15)
    
    tree_frame = tk.Frame(main_frame, bg='#ffffff')
    tree_frame.pack(fill='both', expand=True, pady=10)
    
    style = ttk.Style()
    style.configure('Treeview', background='#ffffff', foreground='#333333', rowheight=28, fieldbackground='#ffffff')
    style.configure('Treeview.Heading', background=HEADER_BG, foreground=HEADER_FG, font=('微软雅黑', 10, 'bold'))
    
    o_tree = ttk.Treeview(tree_frame, columns=('id','no','dep','arr','time','price','status','ctime'), show='headings')
    o_tree.heading('id', text='订单号')
    o_tree.heading('no', text='车次')
    o_tree.heading('dep', text='出发站')
    o_tree.heading('arr', text='到达站')
    o_tree.heading('time', text='发车时间')
    o_tree.heading('price', text='票价(元)')
    o_tree.heading('status', text='状态')
    o_tree.heading('ctime', text='购票时间')
    
    o_tree.column('id', width=140, anchor='center')
    o_tree.column('no', width=70, anchor='center')
    o_tree.column('dep', width=80, anchor='center')
    o_tree.column('arr', width=80, anchor='center')
    o_tree.column('time', width=80, anchor='center')
    o_tree.column('price', width=80, anchor='center')
    o_tree.column('status', width=70, anchor='center')
    o_tree.column('ctime', width=120, anchor='center')
    
    vsb = ttk.Scrollbar(tree_frame, orient='vertical', command=o_tree.yview)
    o_tree.configure(yscrollcommand=vsb.set)
    
    o_tree.pack(side='left', fill='both', expand=True)
    vsb.pack(side='right', fill='y')
    
    user_orders = [o for o in ALL_ORDERS if o['user_id'] == CURRENT_USER['id_card']]
    for order in user_orders:
        o_tree.insert('', 'end', values=(
            order['order_id'], order['train_no'], order['departure'],
            order['arrival'], order['time'], f'{order["price"]:.2f}',
            order['status'], order['create_time']
        ))
    
    def do_refund():
        selected = o_tree.selection()
        if not selected:
            messagebox.showwarning('警告', '请选择要退票的订单')
            return
        
        item = o_tree.item(selected[0])
        order_id = item['values'][0]
        train_no = item['values'][1]
        
        if not messagebox.askyesno('确认', '确定要退票吗?'):
            return
        
        for i, order in enumerate(ALL_ORDERS):
            if order['order_id'] == order_id:
                ALL_ORDERS.pop(i)
                
                for train in ALL_TRAINS:
                    if train['train_no'] == train_no:
                        train['seats'] += 1
                        break
                
                def save_data():
                    save_trains()
                    save_orders()
                
                def after_save():
                    messagebox.showinfo('成功', '退票成功')
                    show_orders(root)
                
                run_in_thread(save_data, after_save)
                return
    
    def do_change():
        selected = o_tree.selection()
        if not selected:
            messagebox.showwarning('警告', '请选择要改签的订单')
            return
        
        item = o_tree.item(selected[0])
        old_order_id = item['values'][0]
        old_train_no = item['values'][1]
        
        change_win = tk.Toplevel(root)
        change_win.title('车票改签')
        change_win.geometry('700x550')
        center_window(change_win, 700, 550)
        change_win.configure(bg=BG_COLOR)
        
        header = tk.Frame(change_win, bg=HEADER_BG, height=60)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        title = tk.Label(header, text='🔄 车票改签', font=('微软雅黑', 18, 'bold'),
                         bg=HEADER_BG, fg=HEADER_FG)
        title.pack(pady=15)
        
        main_frame_c = tk.Frame(change_win, bg=BG_COLOR)
        main_frame_c.pack(fill='both', expand=True, padx=25, pady=20)
        
        tk.Label(main_frame_c, text='选择新车次:', font=('微软雅黑', 12), bg=BG_COLOR, fg='#333333').pack(pady=10)
        
        tree_frame_c = tk.Frame(main_frame_c, bg='#ffffff')
        tree_frame_c.pack(fill='both', expand=True, pady=12)
        
        change_tree = ttk.Treeview(tree_frame_c, columns=('no','dep','arr','time','price','seats'), show='headings')
        change_tree.heading('no', text='车次')
        change_tree.heading('dep', text='出发站')
        change_tree.heading('arr', text='到达站')
        change_tree.heading('time', text='发车时间')
        change_tree.heading('price', text='票价(元)')
        change_tree.heading('seats', text='余票')
        
        change_tree.column('no', width=80, anchor='center')
        change_tree.column('dep', width=100, anchor='center')
        change_tree.column('arr', width=100, anchor='center')
        change_tree.column('time', width=100, anchor='center')
        change_tree.column('price', width=100, anchor='center')
        change_tree.column('seats', width=80, anchor='center')
        
        available = [t for t in ALL_TRAINS if t['train_no'] != old_train_no and t['seats'] > 0]
        for train in available:
            change_tree.insert('', 'end', values=(
                train['train_no'], train['departure'], train['arrival'],
                train['time'], f'{train["price"]:.2f}', train['seats']
            ))
        
        vsb = ttk.Scrollbar(tree_frame_c, orient='vertical', command=change_tree.yview)
        change_tree.configure(yscrollcommand=vsb.set)
        
        change_tree.pack(side='left', fill='both', expand=True)
        vsb.pack(side='right', fill='y')
        
        def confirm():
            sel = change_tree.selection()
            if not sel:
                messagebox.showwarning('警告', '请选择新车次')
                return
            
            new_item = change_tree.item(sel[0])
            new_train_no = new_item['values'][0]
            
            for old_train in ALL_TRAINS:
                if old_train['train_no'] == old_train_no:
                    old_train['seats'] += 1
                    break
            
            for new_train in ALL_TRAINS:
                if new_train['train_no'] == new_train_no:
                    new_train['seats'] -= 1
                    
                    for order in ALL_ORDERS:
                        if order['order_id'] == old_order_id:
                            order['train_no'] = new_train_no
                            order['departure'] = new_train['departure']
                            order['arrival'] = new_train['arrival']
                            order['time'] = new_train['time']
                            order['price'] = new_train['price']
                            order['status'] = '已改签'
                            break
                    
                    def save_data():
                        save_trains()
                        save_orders()
                    
                    def after_save():
                        messagebox.showinfo('成功', '改签成功')
                        change_win.destroy()
                        show_orders(root)
                    
                    run_in_thread(save_data, after_save)
                    return
        
        btn_frame_c = tk.Frame(main_frame_c, bg=BG_COLOR)
        btn_frame_c.pack(pady=15)
        StyledButton(btn_frame_c, text='确认改签', width=14, command=confirm).pack(side='left', padx=15, ipady=5)
        StyledButton(btn_frame_c, text='取消', width=14, command=change_win.destroy).pack(side='left', padx=15, ipady=5)
    
    btn_frame = tk.Frame(main_frame, bg=BG_COLOR)
    btn_frame.pack(pady=10)
    
    refund_btn = tk.Button(btn_frame, text='退 票', font=('微软雅黑', 10),
                          bg='#dc3545', fg='#ffffff', activebackground='#c82333', activeforeground='#ffffff',
                          relief=tk.FLAT, cursor='hand2', padx=20, pady=8, command=do_refund)
    refund_btn.pack(side='left', padx=10, ipady=3)
    
    StyledButton(btn_frame, text='改 签', width=12, command=do_change).pack(side='left', padx=10, ipady=3)
    StyledButton(btn_frame, text='返 回', width=12, command=lambda: show_main(root)).pack(side='left', padx=10, ipady=3)

def main():
    load_users()
    load_orders()
    load_trains()
    
    root = tk.Tk()
    root.title('Mini-12306购票系统')
    center_window(root, 800, 600)
    root.resizable(False, False)
    
    show_home(root)
    root.mainloop()

if __name__ == '__main__':
    main()
