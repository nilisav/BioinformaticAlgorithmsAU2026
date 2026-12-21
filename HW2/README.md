# HW2. Поиск регуляторных мотивов

## 1) Проверка на Rosalind

[BA2C — Profile-most Probable k-mer](https://rosalind.info/problems/ba2c/) — Accepted.
[BA2E — Greedy Motif Search with Pseudocounts](https://rosalind.info/problems/ba2e/) — Accepted.

## 2) Результаты BA2E

Найденные мотивы:

```text
ACATGCTGGTAG
ACTTGCTGGCTC
ACATGCTGGTGG
ACATGCTGGGAG
ACCTGCTGGAGA
ACGTGCTGGCAC
ACATGCTGGTGT
ACCTGCTGGATA
ACGTGCTGGAGA
ACCTGCTGGTGC
ACATGCTGGGGA
ACCTGCTGGGCA
ACCTGCTGGAGC
ACATGCTGGATT
ACATGCTGGGAT
ACCTGCTGGCCC
ACGTGCTGGGAC
ACATGCTGGCGG
ACGTGCTGGTTC
ACATGCTGGTGA
ACATGCTGGTCA
ACTTGCTGGAAA
ACGTGCTGGTAT
ACATGCTGGCCC
ACGTGCTGGATG
```

- Длина мотива (k): 12.
- Количество мотивов (t): 25.
- Score: 64.

### 3.1) Зачем используются pseudocounts?

Псевдосчётчики позволяют избежать нулевых вероятностей при
построении профильной матрицы. Без них отсутствие нуклеотида
в определённой позиции приводит к нулевой вероятности всех
k-меров, содержащих этот нуклеотид в данной позиции.
Добавление единицы к каждому счётчику позволяет учитывать
такие k-меры при поиске мотивов.

### 3.2) Почему GreedyMotifSearch не гарантирует глобально оптимальный результат?

Жадный алгоритм на каждом шаге выбирает наиболее вероятный
k-мер на основе текущего профиля. Выбранные ранее мотивы
в дальнейшем не пересматриваются, поэтому локально оптимальное
решение может препятствовать нахождению глобального оптимума.
В результате алгоритм может вернуть набор мотивов, Score
которого превышает минимально возможное значение.
