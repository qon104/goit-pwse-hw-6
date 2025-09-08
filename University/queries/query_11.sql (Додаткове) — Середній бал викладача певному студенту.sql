SELECT t.fullname AS teacher, s.fullname AS student, ROUND(AVG(g.grade), 2) AS avg_grade
FROM grades g
JOIN subjects subj ON g.subject_id = subj.id
JOIN teachers t ON subj.teacher_id = t.id
JOIN students s ON g.student_id = s.id
WHERE t.id = 1 AND s.id = 1;
