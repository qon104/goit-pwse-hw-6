SELECT s.fullname, g.grade, g.date_of
FROM students s
JOIN grades g ON s.id = g.student_id
WHERE s.group_id = 1 AND g.subject_id = 1
AND g.date_of = (
    SELECT MAX(date_of)
    FROM grades g2
    WHERE g2.student_id = s.id AND g2.subject_id = 1
);
