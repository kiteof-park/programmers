## COUNT() 함수
- `COUNT()`는 **행의 개수를 세는 집계 함수**
- 괄호 안에 무엇을 넣느냐에 따라 `NULL` 처리 방식이 달라진다.

#### 예시 테이블 USERS

| id | name | age |
|---|---|---|
| 1 | 민수 | 20 |
| 2 | 지수 | NULL |
| 3 | 영희 | 20 |
| 4 | 철수 | 30 |

### 1. COUNT(*) : 전체 행 개수
- 컬럼 값에 `NULL`이 있어도 모든 행의 개수를 센다.
- 전체 행 개수를 구할 때 사용
```sql
SELECT COUNT(*)
FROM USERS;
-- 결과: 4
```

### 2. COUNT(컬럼) : NULL을 제외한 개수
- `age` 컬럼의 값이 `NULL`인 행을 제외한다.
- 값이 같은 행은 각각 센다.
```sql
SELECT COUNT(age)
FROM USERS;
-- 결과: 3
```

### 3. COUNT(DISTICT 컬럼) : 중복과 NULL을 제외한 함수
- `NULL`을 제외한 서로 다른 값은 `20`, `30`이므로 결과는 `2`
```sql
SELECT COUNT(DISTINCT age)
FROM USERS;
-- 결과: 2
```