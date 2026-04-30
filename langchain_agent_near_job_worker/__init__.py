'''Generic NEAR utility helpers for LangChain Agent - NEAR Job Worker.'''

from __future__ import annotations

def normalize_account_id(account_id: str) -> str:
    '''Return a stripped, lower-case NEAR account id.'''
    return account_id.strip().lower()

def yocto_to_near(amount: int | str) -> float:
    '''Convert a yoctoNEAR integer/string amount to NEAR.'''
    return int(amount) / 10**24

def near_to_yocto(amount: int | float | str) -> int:
    '''Convert a NEAR amount to yoctoNEAR.'''
    return int(float(amount) * 10**24)
