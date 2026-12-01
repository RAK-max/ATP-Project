/*
=========================================
FRONTEND SCRIPTS
Confirmation before customer checkout
=========================================
*/

function confirmCheckout() {
    return confirm(
        "Are you sure you want to check out this customer? " +
        "The final bill will be calculated and the room will become vacant."
    );
}