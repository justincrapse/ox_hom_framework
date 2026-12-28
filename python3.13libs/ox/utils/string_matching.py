import re
import logging

ox_logger = logging.getLogger("ox_logger")


def is_substring_match(substring, string_to_compare, case_insensitive=True):
    string_to_compare = string_to_compare.lower() if case_insensitive else string_to_compare
    substring = substring.lower() if case_insensitive else substring
    substring_split = substring.split("!")
    substring_positive_list = substring_split[0].split(" ")
    substring_negative_list = substring_split[1].split(" ") if len(substring_split) == 2 else None
    positive_match = any([i in string_to_compare for i in substring_positive_list])
    negative_match = any([i in string_to_compare for i in substring_negative_list]) if substring_negative_list else None
    if negative_match or not positive_match:
        result = False
    else:
        result = True
    ox_logger.info(f"substring: {substring}, string: {string_to_compare}. Result: {result}")
    return result
