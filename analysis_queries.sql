-- Optional SQL practice queries for a table named netflix_titles
SELECT type, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY type
ORDER BY title_count DESC;

SELECT release_year, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY release_year
ORDER BY release_year;

SELECT country, COUNT(*) AS title_count
FROM netflix_titles
WHERE country IS NOT NULL AND country <> ''
GROUP BY country
ORDER BY title_count DESC
LIMIT 10;

SELECT rating, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY rating
ORDER BY title_count DESC;

SELECT listed_in, COUNT(*) AS title_count
FROM netflix_titles
GROUP BY listed_in
ORDER BY title_count DESC
LIMIT 10;
