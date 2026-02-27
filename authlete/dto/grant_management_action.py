#
# Copyright (C) 2024 Authlete, Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
# either express or implied. See the License for the specific
# language governing permissions and limitations under the
# License.


from enum import Enum, auto


class GrantManagementAction(Enum):
    OK             = auto()
    NO_CONTENT     = auto()
    NOT_FOUND      = auto()
    NO_CLIENT      = auto()
    UNAUTHORIZED   = auto()
    FORBIDDEN      = auto()
    CALLER_ERROR   = auto()
    AUTHLETE_ERROR = auto()
