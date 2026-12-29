때려 맞춘거라 `IN`에 대해 다시 정리해보자

## IN( ) 사용법
`IN`은 **왼쪽 값이 괄호 안의 항목 중 하나와 같으면 참**이다.


### 1. 괄호 안에 값 목록 넣기
한 컬럼의 값이 여러 후보 중 하나인지 확인한다.
```sql
SELECT *
FROM ANIMAL_INS
WHERE NAME IN ('Lucy', 'Ella', 'Pickle');
```

### 2. 괄호 안에 컬럼이나 표현식 넣기
왼쪽 값을 각 행의 여러 컬럼 또는 표현식 결과과 비교한다.
```sql
SELECT *
FROM DEVELOPER_INFOS
WHERE 'Python' IN (SKILL_1, SKILL_2, SKILL_3);
```
또는
```sql
SELECT *
FROM DEVELOPER_INFOS
WHERE 'PYTHON' IN (
    UPPER(SKILL_1),
    UPPER(SKILL_2),
    UPPER(SKILL_3)
);
```