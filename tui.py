import csv
from datetime import datetime


def home(STATE_FILE, TODO_FILE, SESSIONS_DIR):
    try:
        from rich import box
        from rich.align import Align
        from rich.console import Console
        from rich.panel import Panel
        from rich.table import Table
    except ImportError:
        print("ERROR: You need 'rich' for the UI. Run: pip install rich")
        return

    console = Console()

    # --- 1. Get Data ---

    # Active Session
    if STATE_FILE.exists():
        project, start = STATE_FILE.read_text().split(",")
        start_dt = datetime.fromisoformat(start)
        elapsed = int((datetime.now() - start_dt).total_seconds() / 60)
        status_text = f"[bold green]ACTIVE SESSION[/bold green]\nProject: [cyan]{project}[/cyan]\nTime: {elapsed} min"
        status_style = "green"
    else:
        status_text = "[dim]No active session. Ready to work?[/dim]"
        status_style = "white"

    # Todos
    todo_rows = []
    if TODO_FILE.exists():
        with open(TODO_FILE) as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["status"] == "open":
                    todo_rows.append(row)

    # Sort todos (simple sort by due date, handle None)
    todo_rows.sort(key=lambda x: x["due"] or "9999-99-99")

    # Last Session
    last_session = "None"
    sessions_file = SESSIONS_DIR / "sessions.csv"
    if sessions_file.exists():
        with open(sessions_file) as f:
            lines = f.readlines()
            if len(lines) > 1:
                last_session_data = lines[-1].strip().split(",")
                # date, project, start, end, duration
                last_session = f"{last_session_data[1]} ({last_session_data[4]} min) on {last_session_data[0]}"

    # --- 2. Build UI ---

    console.clear()
    console.rule(
        f"[bold blue]LDG Home[/bold blue] • {datetime.now().strftime('%A %d %B, %H:%M')}"
    )
    print()

    # Status Panel
    console.print(
        Panel(
            Align.center(status_text),
            title="Current Status",
            border_style=status_style,
            padding=(1, 2),
        )
    )
    print()

    # Todo Table
    table = Table(
        title="Priority Tasks", box=box.SIMPLE_HEAD, show_lines=False, width=80
    )
    table.add_column("ID", style="dim", width=4)
    table.add_column("Task", style="bold")
    table.add_column("Project", style="cyan")
    table.add_column("Due", style="magenta")

    if not todo_rows:
        table.add_row("", "No open tasks! 🎉", "", "")
    else:
        for row in todo_rows[:5]:  # Show top 5
            table.add_row(
                row["id"], row["content"], row["project"] or "-", row["due"] or ""
            )

    console.print(table)
    print()

    # Footer info
    console.print(f"[dim]Last Session: {last_session}[/dim]", justify="center")
    print()
