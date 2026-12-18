# Lab 1a – Knowledge Bases in Prolog

## KB1 – Basic Facts
KB1 contains basic facts about the college library, such as books, members, and library status. For example book(python) means Python is a book, member(reeva) means Reeva is a member and libraryOpen means the library is open. Each fact ends with a full stop (.).
Example :
?- book(ai).
true.
?- member(priya).
true.
?- member(rohan).
false.

## KB2 – Facts and Rules
KB2 contains facts and rules about reading habits and borrowing books. The `:-` symbol means "if". For example reeva likes reading because she has free time, and she borrows books because she likes reading.
Example :
?- likesreading(reeva).
true.
?- borrowsbook(bikash).
true.
?- borrowsbook(priya).
false.

## KB3 – Logical Conditions and Rules
KB3 uses multiple conditions in rules. A comma (`,`) means AND. For example Reeva can enter the study room if she is a member and has an ID card. Priya can enter because she is a member and has a pass.".
Example :
?- entersStudyRoom(reeva).
true.
?- entersStudyRoom(priya).
true.
?- entersStudyRoom(bikash).
false.

## KB4 – Facts with Multiple Arguments
KB4 contains facts about borrowed books. For example borrowed(reeva, python) means Reeva borrowed the Python book. The first argument is the member, and the second is the book.
Example :
?- borrowed(reeva, python).
true.
?- borrowed(bikash, ai).
true.
?- borrowed(priya, python).
false.

## KB5 – Variables in Rules
KB5 uses variables X, Y, and Z to find members who borrowed the same book. For example, Bikash and Priya both borrowed AI. This rule works for different members and books.
Example :
?- readsSameBook(bikash, priya).
true.
?- readsSameBook(reeva, bikash).
false.
?- readsSameBook(reeva, reeva).
true.
