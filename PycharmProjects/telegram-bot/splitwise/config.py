import logging
from typing import Final
from splitwise.common import get_token

BOT_TOKEN: Final = get_token()

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logging.getLogger("requests").setLevel(logging.WARNING)
logger = logging.getLogger(__name__)

WAITING_GROUP_NAME, WAITING_JOIN_ID, WAITING_USER_INPUT = range(3)

selected_members = {}
