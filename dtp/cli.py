"""CLI entry point for datatest-platform."""

import typer

from dtp import bootstrap as bootstrap_mod
from dtp import validate as validate_mod
from dtp import upgrade as upgrade_mod

app = typer.Typer(
    name="dtp",
    help="Bootstrap standardized testing framework for data product repositories",
)


@app.command()
def bootstrap(
    template: str = typer.Argument(..., help="Template to bootstrap (e.g. data-tests)")
) -> None:
    """Bootstrap a data product testing framework in the current repository."""
    if template != "data-tests":
        typer.echo(f"Unknown template: {template}. Currently only 'data-tests' is supported.")
        raise typer.Exit(1)
    bootstrap_mod.run()


@app.command()
def validate() -> None:
    """Validate that the testing framework is properly configured."""
    validate_mod.run()


@app.command()
def upgrade(
    force: bool = typer.Option(False, "--force", "-f", help="Overwrite customized files with latest templates"),
) -> None:
    """Upgrade template files. Adds new files; overwrites config, preserves customized files unless --force."""
    upgrade_mod.run(force=force)


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context) -> None:
    if ctx.invoked_subcommand is None:
        typer.echo("Use 'dtp bootstrap data-tests', 'dtp upgrade', or 'dtp validate'")
        raise typer.Exit(0)


if __name__ == "__main__":
    app()
