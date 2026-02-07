import logging

# Configure logging system
logging.basicConfig(
    filename="file_organizer.log",      # Log file name
    level=logging.INFO,                 # Minimum log level
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Create logger instance
logger = logging.getLogger()
