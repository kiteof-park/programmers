## 의문의 시작
두 쿼리의 결과가 같은 이유는 뭘까?  
`ANIMAL_ID`가 PK라고 가정했을 때, MySQL은 PK를 기준으로 정렬하는건가?

```sql
SELECT *
FROM ANIMAL_INS
ORDER BY ANIMAL_ID;
```
```sql
SELECT *
FROM ANIMAL_INS
```
---

### 1. MySQL의 기본 정렬 방식은? 없다 !!
위에서 두 쿼리가 같은 결과를 반환한건 우연일 뿐이다.
- MySQL은 `ORDER BY`를 쓰지 않으면 결과 순서를 보장하지 않는다.
- `PK`를 기준으로 정렬해 주는 것도 아니다.

### 2. 그런데 PK 순서로 나오는 이유
- InnoDB는 데이터를 **`PK` 순서로 저장**한다.  
- 조건 없이 전체를 조회하면, 보통 **저장된 순서대로 읽어서 정렬된 것 처럼 보인다.**
- WHERE 때문에 다른 인덱스를 쓰거나 `JOIN`, `GROUP BY`, `DISTINCT`를 쓰면 순서가 달라질 수 있다.
