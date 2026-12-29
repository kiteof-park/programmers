## IN( )과 FIND_IN_SET( )
처음에 문제를 풀 때 `%LIKE%`를 쓰기 싫어서 일부러 `IN`을 사용했는데 오답이었다.

```sql
SELECT *
FROM CAR_RENTAL_COMPANY_CAR
WHERE OPTIONS IN ('네비게이션')
ORDER BY CAR_ID DESC;
```
### 한 눈에 비교
| 구분 | IN( ) | FIND_IN_SET( ) |
|---|---|---|
| 용도 | 컬럼 값이 여러 후보 중 하나인지 확인 | 콤마로 구분된 문자열에 값이 있는지 확인 |
| 비교 대상 | 컬럼 값 전체 | 콤마로 나눈 항목 하나하나 |
| 결과 | 참 / 거짓 | 위치 (1부터 시작, 없으면 0) |
| 지원 DB | 대부분의 DB | MySQL, MariaDB |

---

### IN( )
- `IN`은 컬럼 값이 괄호 안의 후보 중 하나와 **정확히 같은지 비교**한다.

```sql
-- 자동차 종류가 세단이거나 SUV인 자동차
SELECT *
FROM CAR_RENTAL_COMPANY_CAR
WHERE CAR_TYPE IN('세단', 'SUV');
```
#### 🚨 IN( ) 주의할 점
- `IN`은 문자열의 일부가 포함됐는지는 찾지 못한다.

---

### FIND_IN_SET( )
- `FIND_IN_SET(찾을값, 콤마로 구분된 문자열)`
- `FIND_IN_SET`은 찾을 값이 몇번째 항목인지 반환한다.  

```sql
-- 결과: 2
SELECT FIND_IN_SET('네비게이션', '스마트키,네비게이션,열선시트'); 
-- 결과: 0
SELECT FIND_IN_SET('네비게이션', '가죽시트,열선시트');
```
- MySQL은 0을 거짓, 0이 아닌 숫자를 참으로 본다.
- 그래서 `WHERE`에 `> 0` 없이 써도 된다.

```sql
-- 네비게이션 옵션이 포함된 자동차
SELECT CAR_ID, CAR_TYPE, DAILY_FEE, OPTIONS
FROM CAR_RENTAL_COMPANY_CAR
WHERE FIND_IN_SET('네비게이션', OPTIONS)
ORDER BY CAR_ID DESC;
```

#### 🚨 FIND_IN_SET() 주의할 점
- 인자 순서는 찾을 값이 먼저, 컬럼이 나중이다.
- 콤마 뒤에 공백이 있으면 찾지 못한다.

  ```sql
  -- 결과: 0(네비게이션을 찾지 못함)
  SELECT FIND_IN_SET('네비게이션', '스마트키, 네비게이션');
  ```
- 구문자는 콤마(`,`)만 가능하다.
- 한 번에 값 하나만 찾는다. 여러 개를 찾으려면 `OR`나 `AND`로 잇는다.

---

## 정리
- 값 전체를 여러 후보와 비교할 때: `IN()`
- 콤마로 구분된 목록에서 항목을 찾을 때: `FIND_IN_SET()`
- 문자열에 글자가 포함됐는지 볼 때: `LIKE`