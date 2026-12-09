"""Structured logging utility for test framework."""
import logging
import sys
from datetime import datetime
from pathlib import Path

from config.settings import Settings


class LoggerSetup:
    """Configure logging with per-run file and console output."""

    _loggers = {}
    _file_handler = None

    @classmethod
    def get_logger(cls, name: str) -> logging.Logger:
        """Get or create a logger with consistent formatting."""
        if name in cls._loggers:
            return cls._loggers[name]

        logger = logging.getLogger(name)
        logger.setLevel(logging.INFO)

        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)

        # File handler (single per run)
        if cls._file_handler is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            log_file = Settings.LOGS_DIR / f'test_run_{timestamp}.log'
            cls._file_handler = logging.FileHandler(log_file)
            cls._file_handler.setLevel(logging.DEBUG)

        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(name)s: %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(formatter)
        cls._file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(cls._file_handler)

        # Suppress noisy third-party loggers
        logging.getLogger('urllib3').setLevel(logging.WARNING)
        logging.getLogger('selenium').setLevel(logging.WARNING)

        cls._loggers[name] = logger
        return logger


def get_logger(name: str) -> logging.Logger:
    """Convenience function to get a configured logger."""
    return LoggerSetup.get_logger(name)