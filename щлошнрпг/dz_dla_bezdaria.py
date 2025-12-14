
kara = """
CREATE TABLE Books (
id PRIMARY KEY AUTOINCREMENT
title  TEXT NOT NULL
author  TEXT NOT NULL 
year_published  INTEGER
pages  INTEGER
genre  TEXT
);
"""

r = """
INSERT INTO Books(title,author,year_published,pages,genre)
VALUES ("Introduction Elixir","José Valim",2016,240,"Programming") #ХОРОШАЯ ОТСЫЛКА
"""

rr = """
INSERT INTO Books(title,author,year_published,pages,genre)
VALUES ("Introduction to Databases","Anna Ivanov",2020,198,"Educational")
"""

print_a = """
DELETE FROM Books WHERE year_published > 1950
"""

oke = """
UPDATE Books SET pages = pages + 10 WHERE genre = "Programming" #OK
"""

rrrr = """
SELECT genre,COUNT(title) FROM Books GROUP BY genre
"""

p = """
SELECT author,AVG(pages) FROM Books GROUP BY author
"""

o = """
SELECT DISTINCT FROM Books GROUP BY genre
"""

n = """
SELECT author,COUNT(title) FROM Books WHERE author = "J.R.R. Tolkien" AND pages > 300 #hahaha
"""

da = """
SELECT author,COUNT(title) FROM Books GROP BY author 
"""

#МНЕ ОЧЕНЬ ЛЕНЬ,ЧЕСТНО

ttttrrrrrttt = """
SELECT title FROM Books WHERE pages > (SELECT AVG(pages) FROM Books)
"""

rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr = """
SELECT titlE FROM Books WHERE year_published < (SELECT AVG(year_published) FROM Books)
"""

okeoke = """
SELECT MIN( year_published),title FROM Books #изи 
"""