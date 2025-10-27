books = {}
members = []
genres = ("Fiction", "Non-Fiction", "Sci-Fi")

def add_book(isbn, title, author, genre, total_copies):
    if isbn not in books and genre in genres:
        books[isbn] = {"title": title, "author": author, "genre": genre, "total_copies": total_copies}
        return "Book added successfully"
    else:
        return "Book already exists or invalid genre"

def add_member(member_id, name, email):
    for m in members:
        if m["member_id"] == member_id:
            return "Member already exists"
    members.append({"member_id": member_id, "name": name, "email": email, "borrowed_books": []})
    return "Member added successfully"

def search_books(keyword):
    results = [b for b in books.values() if keyword.lower() in b["title"].lower() or keyword.lower() in b["author"].lower()]
    return results

def update_book(isbn, title=None, author=None, genre=None, total_copies=None):
    if isbn in books:
        if title: books[isbn]["title"] = title
        if author: books[isbn]["author"] = author
        if genre and genre in genres: books[isbn]["genre"] = genre
        if total_copies is not None: books[isbn]["total_copies"] = total_copies
        return "Book updated successfully"
    return "Book not found"

def delete_book(isbn):
    if isbn in books:
        del books[isbn]
        return "Book deleted successfully"
    return "Book not found"

def borrow_book(member_id, isbn):
    for m in members:
        if m["member_id"] == member_id and len(m["borrowed_books"]) < 3 and isbn in books and books[isbn]["total_copies"] > 0:
            m["borrowed_books"].append(isbn)
            books[isbn]["total_copies"] -= 1
            return "Book borrowed successfully"
    return "Cannot borrow book"

def return_book(member_id, isbn):
    for m in members:
        if isbn in m["borrowed_books"]:
            m["borrowed_books"].remove(isbn)
            books[isbn]["total_copies"] += 1
            return "Book returned successfully"
    return "Book not found in borrowed list"