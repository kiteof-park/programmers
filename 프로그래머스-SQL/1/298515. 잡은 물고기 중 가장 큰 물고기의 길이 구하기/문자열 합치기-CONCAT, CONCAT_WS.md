## 1. CONCAT( )
`CONCAT()`으로 여러 문자열이나 값을 하나로 합칠 수 있다.

### 기본 사용법
```sql
CONCAT(값1, 값2, ...)
```
- 숫자는 자동으로 문자열로 변환된다.
- 공백이나 구분자는 직접 넣어야한다,
- 컬럼이나 함수 결과도 사용할 수 있다.

```sql
SELECT CONCAT('Hello', 'World');        -- 결과: HelloWorld
SELECT CONCAT('Hello', ' ', 'World');   -- 결과: Hello World
SELECT CONCAT(MAX(LENGTH), 'cm')        -- 결과: 50.00cm
```
---
## 2. CONCAT_WS( )
첫 번째 인자로 구분자를 지정해 구분자를 넣어 합칠 수 있다.

### 기본 사용법
```sql
CONCAT_WS(구분자, 값1, 값2, ...)
```
```sql
SELECT CONCAT_WS('-', '2026', '12', '29');      -- 결과: 2026-12-29
SELECT CONCAT_WS(', ', '서울', '부산', '대구');   -- 결과: 서울, 부산, 대구
```
---
## 3. CONCAT과 CONCAT_WS이 NULL을 처리하는 방식 
| 함수 | `NULL` 처리 | 예시 결과 |
|---|---|---|
| `CONCAT()` | 인자 중 하나라도 `NULL`이면 결과가 `NULL` | `CONCAT('A', NULL, 'B')` → `NULL` |
| `CONCAT_WS()` | 구분자 뒤의 `NULL` 인자는 건너뜀 | `CONCAT_WS('-', 'A', NULL, 'B')` → `A-B` |

#### ✨[참고] `CONCAT()`에서 `NULL`을 빈 문자열로 처리 - `IFNULL()`
```sql
SELECT CONCAT('이름: ', IFNULL(NAME, ''))
FROM ANIMAL_INS;
```

#### 🚨 주의할 점 `+`와 `CONCAT()`
MySQL의 `+`는 문자열 연결이 아니라 숫자 덧셈이므로,
문자열을 합칠 때는` `CONCAT()`을 사용해야 한다.