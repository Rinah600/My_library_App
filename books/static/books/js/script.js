
// BOOK SEARCH FUNCTIONALITY

const searchInput = document.getElementById("bookSearch");

if (searchInput) {

    searchInput.addEventListener("input", function () {

        const searchValue = searchInput.value.toLowerCase();

        const bookCards = document.querySelectorAll(".book-card");

        let visibleBooks = 0;

        bookCards.forEach(function (card) {

            const bookInformation = card.textContent.toLowerCase();

            if (bookInformation.includes(searchValue)) {

                card.style.display = "block";
                visibleBooks++;

            } else {

                card.style.display = "none";

            }

        });

        // Show message if no books match

        const noResults = document.getElementById("noResults");

        if (noResults) {

            noResults.hidden = visibleBooks !== 0;

        }

    });

}


// LOGOUT CONFIRMATION

function confirmLogout() {

    return confirm("Are you sure you want to logout?");

}
