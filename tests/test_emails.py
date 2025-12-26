from django.conf import settings
from django.core.mail.backends.locmem import EmailBackend
from pathlib import Path


def test_gitignore():
    """Проверяет наличие файла .gitignore в корне проекта."""
    gitignore_path = Path(settings.BASE_DIR) / ".gitignore"
    assert gitignore_path.is_file(), (
        f"В корне проекта отсутствует файл `.gitignore`: "
        f"{gitignore_path.absolute()}"
    )

    with open(gitignore_path, "r", encoding="utf-8", errors="ignore") as fh:
        gitignore = fh.read()

    assert "sent_emails/" in gitignore, (
        "Убедитесь, что директория `sent_emails/`, служащая для хранения "
        "e-mail сообщений, указана в файле `.gitignore` в корне проекта."
    )


def test_email_backend_settings():
    assert hasattr(
        settings, "EMAIL_BACKEND"
    ), "Убедитесь, что в проекте задана настройка `EMAIL_BACKEND`."
    assert EmailBackend.__module__ in settings.EMAIL_BACKEND, (
        "Убедитесь, что файловый бэкенд для отправки e-mail подключен с "
        "помощью настройки `EMAIL_BACKEND`."
    )
    expected_email_file = settings.BASE_DIR / "sent_emails"
    assert getattr(settings, "EMAIL_FILE_PATH", "") == expected_email_file, (
        "Убедитесь, что в настройке `EMAIL_FILE_PATH` указан путь `BASE_DIR / "
        "'sent_emails'`."
    )
