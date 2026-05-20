from django.shortcuts import render

from .data import AUTHORS, BOOKS, LOANS


def home(request):
    return render(request, "library/index.html", {
        "total_books": len(BOOKS),
        "total_authors": len(AUTHORS),
        "total_loans": len(LOANS),
    })


def book_list(request):
    return render(request, "library/books.html", {"books": BOOKS})


def author_list(request):
    return render(request, "library/authors.html", {"authors": AUTHORS})


def loan_list(request):
    return render(request, "library/loans.html", {"loans": LOANS})
