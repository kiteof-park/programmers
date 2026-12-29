## MySQL NULL 처리 함수

### 1. IFNULL(값, 대체값) - NULL이면 다른 값으로 바꾸기

```sql
SELECT IFNULL(NULL, 0); -- 결과: 0
SELECT IFNULL('홍길동', '익명') -- 결과: 홀길동
```

### 2. COALESCE(값1, 값2, ...) - 처음으로 NULL이 아닌 값 선택하기

```sql
SELECT COALESCE(NULL, NULL, '기본값') -- 결과: 기본값
```

### 3. NULLIF(값1, 값2) - 두 값이 같으면 NULL 반환하기

```sql
SELECT NULLIF(10, 10); -- 결과: NULL
SELECT NULLIF(10, 20); -- 결과: 10
```

### 4. ISNULL - NULL 조건 검사

```sql
SELECT *
FROM users
WHERE phone IS NULL; -- 결과: users 테이블에서 phone 컬럼값이 NULL인 데이터(모든 컬럼의 값)
```