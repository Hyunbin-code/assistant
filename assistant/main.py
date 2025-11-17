"""
Main entry point for Context-Aware Assistant
맥락 인식 어시스턴트 메인 진입점
"""

import argparse
import asyncio
import logging
import sys
from pathlib import Path
from typing import Optional

# Will be implemented in future phases
# from assistant.context_manager.recorder import ScreenRecorder
# from assistant.system_monitor.apps import ApplicationTracker
# from assistant.ai_engine.llm_client import get_llm_client
# from assistant.interface.api.server import start_api_server


def setup_logging(level: str = "INFO") -> None:
    """Set up logging configuration"""
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
        ]
    )


def parse_args() -> argparse.Namespace:
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description="Context-Aware AI Assistant - Know your context automatically",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Start the assistant
  python -m assistant

  # Start with voice interface
  python -m assistant --voice

  # Start API server only
  python -m assistant --api-only

  # Enable debug logging
  python -m assistant --debug

For more information, visit: https://github.com/yourusername/context-aware-assistant
        """
    )

    parser.add_argument(
        "--config",
        type=Path,
        default=Path("config/config.yaml"),
        help="Path to configuration file (default: config/config.yaml)"
    )

    parser.add_argument(
        "--voice",
        action="store_true",
        help="Enable voice interface"
    )

    parser.add_argument(
        "--api-only",
        action="store_true",
        help="Start API server only (no voice, no recording)"
    )

    parser.add_argument(
        "--no-recording",
        action="store_true",
        help="Disable screen recording"
    )

    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="Context-Aware Assistant v0.1.0"
    )

    return parser.parse_args()


async def run_assistant(
    config_path: Path,
    enable_voice: bool = False,
    enable_recording: bool = True,
    api_only: bool = False,
) -> None:
    """
    Main async function to run the assistant

    This will be implemented in Phase 1-2:
    - Start screen recording (if enabled)
    - Start system monitoring
    - Start API server
    - Start voice interface (if enabled)
    - Main event loop
    """
    logger = logging.getLogger(__name__)

    logger.info("=" * 60)
    logger.info("Context-Aware AI Assistant")
    logger.info("맥락을 이해하는 AI 어시스턴트")
    logger.info("=" * 60)
    logger.info(f"Config: {config_path}")
    logger.info(f"Voice: {enable_voice}")
    logger.info(f"Recording: {enable_recording}")
    logger.info(f"API Only: {api_only}")
    logger.info("=" * 60)

    # TODO: Phase 1 Week 1
    # - Load configuration from config_path
    # - Initialize database
    # - Set up data directories

    # TODO: Phase 1 Week 2
    # if enable_recording and not api_only:
    #     recorder = ScreenRecorder()
    #     await recorder.start()
    #     logger.info("✓ Screen recording started")

    # TODO: Phase 1 Week 3
    # if not api_only:
    #     app_tracker = ApplicationTracker()
    #     app_tracker.start()
    #     logger.info("✓ System monitoring started")

    # TODO: Phase 2 Week 8
    # api_server = start_api_server()
    # logger.info("✓ API server started on http://localhost:8080")

    # TODO: Phase 2 Week 7
    # if enable_voice:
    #     voice_interface = VoiceInterface()
    #     await voice_interface.start()
    #     logger.info("✓ Voice interface started")

    logger.info("\n🚀 Assistant is ready!")
    logger.info("Press Ctrl+C to stop\n")

    try:
        # Main event loop - just wait for now
        # In real implementation, this will handle events
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        logger.info("\n\nShutting down gracefully...")
        # TODO: Clean up resources
        logger.info("✓ Shutdown complete")


def main() -> None:
    """Main entry point"""
    args = parse_args()

    # Set up logging
    log_level = "DEBUG" if args.debug else "INFO"
    setup_logging(log_level)

    # Validate config file exists
    if not args.config.exists():
        print(f"Error: Config file not found: {args.config}")
        print("Please create config/config.yaml or specify --config")
        sys.exit(1)

    # Run the assistant
    try:
        asyncio.run(
            run_assistant(
                config_path=args.config,
                enable_voice=args.voice,
                enable_recording=not args.no_recording,
                api_only=args.api_only,
            )
        )
    except KeyboardInterrupt:
        pass
    except Exception as e:
        logging.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
