from functools import wraps

from telethon.errors import (
    UserNotParticipantError,
    ChatAdminRequiredError,
)

from telethon.tl.functions.channels import GetParticipantRequest
from telethon.tl.types import (
    ChannelParticipant,
    ChannelParticipantAdmin,
    ChannelParticipantCreator,
)


class BotNotAdminError(Exception):
    """Bot is not administrator in required channel."""
    pass


class UserNotJoinedError(Exception):
    def __init__(self, channels: list[int]):
        self.channels = channels
        super().__init__(
            f"User has not joined required channels: {channels}"
        )


def join_required(chats: list[int]):
    def decorator(func):

        @wraps(func)
        async def wrapper(event, *args, **kwargs):

            client = event.client
            user_id = event.sender_id

            # Skip groups if desired
            if getattr(event, "chat_id", 0) < 0:
                return await func(event, *args, **kwargs)

            not_joined = []

            for chat_id in chats:

                try:
                    participant = await client(
                        GetParticipantRequest(
                            channel=chat_id,
                            participant=user_id,
                        )
                    )

                    if not isinstance(
                        participant.participant,
                        (
                            ChannelParticipant,
                            ChannelParticipantAdmin,
                            ChannelParticipantCreator,
                        ),
                    ):
                        not_joined.append(chat_id)

                except UserNotParticipantError:
                    not_joined.append(chat_id)

                except ChatAdminRequiredError:
                    raise BotNotAdminError(
                        f"Bot must be administrator in channel {chat_id}"
                    )

            if not_joined:
                raise UserNotJoinedError(not_joined)

            return await func(event, *args, **kwargs)

        return wrapper

    return decorator
