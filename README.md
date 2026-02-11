SELECT categories.name, SUM(expenses.amount)
FROM categories
JOIN expenses
ON categories.id = expenses.category_id
GROUP BY categories.name;
