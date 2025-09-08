SELECT DISTINCT subj.name
FROM subjects subj
JOIN grades g ON subj.id = g.subject_id
WHERE g.student_id = 1;
