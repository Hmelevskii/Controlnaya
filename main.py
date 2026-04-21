import flet as ft 
from db import main_db

def main(page: ft.Page):
    page.title = 'Cписок'
    page.theme_mode = ft.ThemeMode.DARK
    items_list = ft.Column()
    filters_type = 'all'
    main_db.init_db()

    def load_items():
        items_list.controls.clear()

        for item_id, name, status in main_db.get_items(filters_type):

            items_list.controls.append(
                ft.Row([
                    ft.Checkbox(value=bool(status), on_change=on_toggle_status(item_id)),
                    ft.Text(name),
                    ft.IconButton(ft.Icons.DELETE, on_click=on_delete(item_id))
                ])
            )
    
    def on_toggle_status(item_id):
        def on_click(e):
            main_db.update_item_status(item_id, int(e.control.value))
            load_items()
        return on_click

    def on_delete(item_id):
        def on_click(e):
            main_db.delete_item(item_id)
            load_items()
        return on_click

    def add_item(e):
        if input_field.value:
            main_db.add_item(input_field.value)
            input_field.value = ''
        load_items()

    def set_filters(value):
        nonlocal filters_type
        filters_type = value
        load_items()

    input_field = ft.TextField(label='Товар', on_submit=add_item)
    add_button = ft.ElevatedButton('Добавить товар', on_click=add_item)

    filters = ft.Row([
        ft.ElevatedButton('Все', on_click=lambda e: set_filters('all')),
        ft.ElevatedButton('Купленое', on_click=lambda e: set_filters('completed')),
        ft.ElevatedButton('Некупленные', on_click=lambda e: set_filters('uncompleted')),
        ])

    page.add(ft.Row(input_field, add_button), filters, items_list)
    load_items()
    
ft.app(main)