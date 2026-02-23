import flet as ft

def main(page: ft.Page):
    page.title = "Flet - estructuras"
    page.window.min_width = 900
    page.window.min_height = 600

    estilo_texto1 = ft.TextStyle(
        color="#1f4bd8",
        weight=ft.FontWeight.BOLD,
        font_family="Arial",
        size=30
    )

    estilo_texto2 = ft.TextStyle(
        color="green",
        weight=ft.FontWeight.W_500,
        font_family="Calibri",
        size=22
    )

    estilo_texto3 = ft.TextStyle(
        color="red",
        weight=ft.FontWeight.NORMAL,
        font_family="Times New Roman",
        size=18
    )

    texto1 = ft.Container(
        content=ft.Text("Arriba", style=estilo_texto1),
        bgcolor="#f6e7af",
        padding=10
    )

    texto2 = ft.Text(
        "Medio",
        style=estilo_texto2
    )

    texto3 = ft.Text(
        "Abajo",
        style=estilo_texto3
    )

    page.add(texto1, texto2, texto3)

if __name__ == "__main__":
    ft.app(target=main)