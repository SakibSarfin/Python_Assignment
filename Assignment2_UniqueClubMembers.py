# Assignment 2: Unique Club Members

dance_club = {"Alice", "Bob", "David", "Emma"}

music_club = {"Bob", "Charlie", "Emma", "Frank"}

# Print all unique students who are in any club
all_students = dance_club.union(music_club)
print("Students in Any Club:")
print(all_students)

# Print the students who are in both clubs
common_students = dance_club.intersection(music_club)
print("\nStudents in Both Clubs:")
print(common_students)

# Print the students who are in Dance Club but not in Music Club
dance_only = dance_club.difference(music_club)
print("\nStudents in Dance Club but not in Music Club:")
print(dance_only)

# Check if Alice is a member of the Music Club or not
if "Alice" in music_club:
    print("\nAlice is a member of Music Club")
else:
    print("\nAlice is NOT a member of Music Club")

# Add George to the Music Club and print updated set
music_club.add("George")
print("\nAfter Adding George to Music Club:")
print(music_club)
