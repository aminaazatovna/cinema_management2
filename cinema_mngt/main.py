from textual.app import App, ComposeResult
from textual.containers import Horizontal, Vertical
from textual.widgets import (
    Header,
    Footer,
    Button,
    Static,
    DataTable,
    Input,
)
from textual.screen import ModalScreen


class AddMovieScreen(ModalScreen):
    CSS = """
    AddMovieScreen {
        align: center middle;
    }

    #dialog {
        width: 60;
        height: 15;
        padding: 2;
        background: #202735;
        border: solid #61afef;
    }

    Input {
        margin: 1 0;
    }

    Button {
        margin: 1;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="dialog"):
            yield Static("Добавление фильма")
            yield Input(placeholder="Название фильма", id="movie_name")
            yield Button("Добавить", id="save")
            yield Button("Отмена", id="cancel")

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "save":
            name = self.query_one("#movie_name", Input).value.strip()

            if name:
                self.dismiss(name)

        elif event.button.id == "cancel":
            self.dismiss(None)


class AddHallScreen(ModalScreen):
    CSS = """
    AddHallScreen {
        align: center middle;
    }

    #dialog {
        width: 60;
        height: 15;
        padding: 2;
        background: #202735;
        border: solid #61afef;
    }

    Input {
        margin: 1 0;
    }
    """

    def compose(self) -> ComposeResult:
        with Vertical(id="dialog"):
            yield Static("Добавление кинозала")
            yield Input(placeholder="Название кинозала", id="hall_name")
            yield Button("Добавить", id="save")
            yield Button("Отмена", id="cancel")

    def on_button_pressed(self, event: Button.Pressed):
        if event.button.id == "save":
            name = self.query_one("#hall_name", Input).value.strip()
            if name:
                self.dismiss(name)

        elif event.button.id == "cancel":
            self.dismiss(None)


class CinemaApp(App):

    TITLE = "Cinema Management"

    CSS = """
    Screen {
        background: #151923;
    }

    #sidebar {
        width: 32;
        background: #202735;
        padding: 1;
        border-right: solid #39465e;
    }

    #content {
        width: 1fr;
        padding: 2;
    }

    #title {
        height: 3;
        content-align: center middle;
        color: #61afef;
        text-style: bold;
    }

    Button {
        width: 100%;
        margin: 1 0;
    }

    #welcome {
        height: 3;
        color: #61afef;
        text-style: bold;
        content-align: center middle;
    }

    #message {
        height: 3;
        color: #98c379;
        content-align: center middle;
    }

    #table {
        height: 1fr;
        margin-top: 1;
    }
    """

    BINDINGS = [
        ("q", "quit", "Выход"),
    ]

    def __init__(self):
        super().__init__()

        self.movies = []
        self.halls = []
        self.sessions = []
        self.bookings = []

    def compose(self) -> ComposeResult:
        yield Header()

        with Horizontal():

            with Vertical(id="sidebar"):
                yield Static("CINEMA MANAGEMENT", id="title")

                yield Button("Главная", id="home")
                yield Button("Добавить фильм", id="add_movie")
                yield Button("Показать фильмы", id="movies")
                yield Button("Удалить фильм", id="delete_movie")

                yield Button("Добавить кинозал", id="add_hall")
                yield Button("Показать кинозалы", id="halls")

                yield Button("Создать сеанс", id="add_session")
                yield Button("Расписание", id="sessions")

                yield Button("Забронировать место", id="book")
                yield Button("Бронирования", id="bookings")
                yield Button("Отменить бронирование", id="cancel")

                yield Button("Выход", id="exit")

            with Vertical(id="content"):
                yield Static(
                    "Добро пожаловать в Cinema Management!",
                    id="welcome"
                )

                yield Static("Готово к работе", id="message")

                yield DataTable(id="table")

        yield Footer()

    def on_mount(self):
        self.show_home()

    def notify_message(self, message):
        self.query_one("#message", Static).update(message)

    def show_home(self):
        self.query_one("#welcome", Static).update(
            "Cinema Management"
        )

        self.notify_message("Выберите действие в меню.")

        table = self.query_one("#table", DataTable)
        table.clear(columns=True)

    def show_table(self, title, headers, data):
        self.query_one("#welcome", Static).update(title)

        table = self.query_one("#table", DataTable)
        table.clear(columns=True)

        table.add_columns(*headers)

        for row in data:
            table.add_row(*[str(value) for value in row])

    def on_button_pressed(self, event: Button.Pressed):
        action = event.button.id

        if action == "home":
            self.show_home()

        elif action == "add_movie":
            self.push_screen(
                AddMovieScreen(),
                self.save_movie
            )

        elif action == "movies":
            data = [
                (i + 1, movie)
                for i, movie in enumerate(self.movies)
            ]

            self.show_table(
                "Список фильмов",
                ["ID", "Название"],
                data
            )

        elif action == "delete_movie":
            if not self.movies:
                self.notify_message("Список фильмов пуст.")
                return

            self.push_screen(
                DeleteScreen(self.movies),
                self.remove_movie
            )

        elif action == "add_hall":
            self.push_screen(
                AddHallScreen(),
                self.save_hall
            )

        elif action == "halls":
            data = [
                (i + 1, hall)
                for i, hall in enumerate(self.halls)
            ]

            self.show_table(
                "Кинозалы",
                ["ID", "Название"],
                data
            )

        elif action == "add_session":
            self.notify_message(
                "Создание сеансов будет добавлено следующим этапом."
            )

        elif action == "sessions":
            self.show_table(
                "Расписание",
                ["ID", "Информация"],
                [
                    (i + 1, str(session))
                    for i, session in enumerate(self.sessions)
                ]
            )

        elif action == "book":
            self.notify_message(
                "Функция бронирования будет добавлена следующим этапом."
            )

        elif action == "bookings":
            self.show_table(
                "Бронирования",
                ["ID", "Информация"],
                [
                    (i + 1, str(booking))
                    for i, booking in enumerate(self.bookings)
                ]
            )

        elif action == "cancel":
            self.notify_message(
                "Функция отмены будет добавлена следующим этапом."
            )

        elif action == "exit":
            self.exit()

    def save_movie(self, name):
        if name:
            self.movies.append(name)
            self.notify_message(f"Фильм «{name}» добавлен.")

    def save_hall(self, name):
        if name:
            self.halls.append(name)
            self.notify_message(f"Кинозал «{name}» добавлен.")

    def remove_movie(self, index):
        if index is not None and 0 <= index < len(self.movies):
            name = self.movies.pop(index)
            self.notify_message(f"Фильм «{name}» удалён.")


class DeleteScreen(ModalScreen):
    CSS = """
    DeleteScreen {
        align: center middle;
    }

    #dialog {
        width: 60;
        height: 18;
        padding: 2;
        background: #202735;
        border: solid #e06c75;
    }

    Button {
        margin: 1;
    }
    """

    def __init__(self, movies):
        super().__init__()
        self.movies = movies

    def compose(self) -> ComposeResult:
        with Vertical(id="dialog"):
            yield Static("Выберите фильм для удаления")

            for i, movie in enumerate(self.movies):
                yield Button(
                    movie,
                    id=f"movie_{i}"
                )

            yield Button("Отмена", id="cancel")

    def on_button_pressed(self, event: Button.Pressed):
        button_id = event.button.id

        if button_id == "cancel":
            self.dismiss(None)

        elif button_id.startswith("movie_"):
            index = int(button_id.split("_")[1])
            self.dismiss(index)


if __name__ == "__main__":
    CinemaApp().run()
