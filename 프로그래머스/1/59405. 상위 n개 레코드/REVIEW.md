## 상위 N개 조회
상위 N개를 조회할 떄는 `ORDER BY`로 순서를 정렬한 뒤 조회 개수를 제한한다.

### 1. MySQL - LIMIT
급여가 높은 직원 상위 5명 조회:
```sql
SELECT *
FROM employees
ORDER BY salary DESC
LIMIT 5;
```

### 2. Oracle 12c 이상 - FETCH FIRST
급여가 높은 직원 상위 5명 조회:
```sql
SELECT *
FROM employees
ORDER BY salary DESC
FETCH FIRST 5 ROWS ONLY;
```

#### ✨ 동점자 포함 : `WITH TIES`
지정한 개수의 행을 반환하되, 마지막 행과 `ORDER BY`의 정렬 기준값이 같은 행도 모두 포함한다.  
**따라서 결과 행 수가 지정한 개수를 초과할 수 있다.**  
`ORDER BY`에 여러 열을 지정했다면, 해당 열의 값이 모두 같아야 동점으로 처리한다.  

```sql
SELECT *
FROM employees
ORDER BY salary DESC
FETCH FIRST 5 ROWS WITH TIES;
```


### 3. Oracle 11g 이하 - ROWNUM
급여가 높은 직원 상위 5명 조회:
서브쿼리에서 먼저 정렬한 다음, 바깥 쿼리에서 개수를 제한한다.
```sql
SELECT *
FROM (
    SELECT *
    FROM employees
    ORDER BY salary DESC
)
WHERE ROWNUM <= 5;
```
#### ⚠️ ROWNUM 주의할 점
ROWNUM은 정렬 순위가 아니라 행이 선택되는 순서에 따라 붙는 번호이므로,   
상위 N개를 조회할 때는 정렬과 개수 제한의 적용 순서에 주의한다.

```sql
-- 전체 직원 중 먼저 선택된 5명을 급여순으로 정렬
SELECT *
FROM employees
WHERE ROWNUM <= 5
ORDER BY salary DESC;
```