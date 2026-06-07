

def compound(principal: float, rate: float, years: float) -> float:
    """Calculate the final value of a principal compounded annually at a fixed rate.

    Args:
        principal: The initial amount in dollars.
        rate: The annual interest rate as a decimal (e.g., 0.10 for 10%).
        years: The duration of compounding in years. Fractional years allowed (0.5 = 6 months).

    Returns:
        The final amount in dollars after compounding.

    Example:
        >>> compound(1000, 0.05, 1)
        1050.0
    """
    
    final_value = principal * (1 + rate) ** years
    
    return final_value

if __name__ == "__main__":

    SDP_RATE = 0.10
    DEPLOYMENT_YEARS = 0.5

    result_5k = compound(5_000, SDP_RATE, DEPLOYMENT_YEARS)
    result_7_5k = compound(7_500, SDP_RATE, DEPLOYMENT_YEARS)
    result_10k = compound(10_000, SDP_RATE, DEPLOYMENT_YEARS)

    
    print(f"SDP $5,000 -> {DEPLOYMENT_YEARS * 12:.0f}mo at {SDP_RATE:.0%} -> ${result_5k:,.2f}")
    print(f"SDP $7,500 -> {DEPLOYMENT_YEARS * 12:.0f}mo at {SDP_RATE:.0%} -> ${result_7_5k:,.2f}")
    print(f"SDP $10,000 -> {DEPLOYMENT_YEARS * 12:.0f}mo at {SDP_RATE:.0%} -> ${result_10k:,.2f}")