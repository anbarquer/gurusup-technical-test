from enum import StrEnum


class ChannelType(StrEnum):
    API = "api"
    WEBSOCKET = "websocket"


class MessageDirection(StrEnum):
    INBOUND = "inbound"
    OUTBOUND = "outbound"
