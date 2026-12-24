"""Claims settings: claim types, claim statuses and table names.

Type: reusable Python module (import it, do not run it as a notebook).
These values are the same in every environment. Environment-specific values
(catalog, schemas, storage) belong in environment_config.py.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ClaimType:
    """One supported claim type."""

    claim_type_id: int
    name: str
    description: str
    source_folder: str
    table: str  # Same table name in the Bronze and Silver schemas.


CLAIM_TYPES: dict[str, ClaimType] = {
    "ub04": ClaimType(1, "UB-04", "Institutional and hospital claims", "ub04", "ub04_claims"),
    "hcfa": ClaimType(2, "HCFA/CMS-1500", "Professional and physician claims", "hcfa", "hcfa_claims"),
    "dental": ClaimType(3, "Dental", "Dental insurance claims", "dental", "dental_claims"),
}

CLAIM_STATUSES: tuple[str, ...] = ("Approved", "Rejected", "Pending")

# Silver tables shared by all claim types.
CLAIMS_STATUS_HISTORY_TABLE = "claims_status_history"
REJECTED_CLAIMS_TABLE = "rejected_claims"

# Gold tables.
CLAIMS_SUMMARY_TABLE = "claims_summary"
CLAIMS_PAYMENT_TABLE = "claims_payment"
CLAIMS_STATUS_TABLE = "claims_status"
