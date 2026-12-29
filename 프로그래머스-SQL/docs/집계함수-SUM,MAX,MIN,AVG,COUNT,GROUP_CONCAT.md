## 집게 함수
집계 함수는 여러 행의 값을 모아 계산해서 값 하나로 만드는 함수
| 함수 | 기능 | 사용 예시 |
|---|---|---|
| `COUNT()` | 개수 | `COUNT(*)` |
| `SUM()` | 합계 | `SUM(PRICE)` |
| `AVG()` | 평균 | `AVG(PRICE)` |
| `MAX()` | 최댓값 | `MAX(PRICE)` |
| `MIN()` | 최솟값 | `MIN(PRICE)` |~~~~
| `GROUP_CONCAT()` | 여러 행의 값을 문자열로 합치기 | `GROUP_CONCAT(NAME)` |

#### ✨[참고] CONCAT과 GROUP_CONCAT
CONCAT()은 한 행 안의 값들을 합치고, GROUP_CONCAT()은 여러 행의 값들을 합친다.

[예시] ANIMAL_INS 테이블
| ANIMAL_TYPE | NAME |
|---|---|
| Dog | Lucy |
| Dog | Max |~~~~
| Cat | Luna |

```sql
-- 결과: Lucy,Max,Luna
SELECT GROUP_CONCAT(NAME) AS NAMES
FROM ANIMAL_INS;
```

### 집계함수와 NULL
- `SUM`, `AVG`, `MAX`, `MIN`은 `NULL`을 제외하고 계산한다.
- `COUNT`는 사용 방법에 따라 의미가 달라진다.

```sql
COUNT(*)                -- 전체 행 수
COUNT(LENGTH)           -- LENGTH가 NULL이 아닌 행 수
COUNT(DISTINCT LENGTH)  -- NULL과 중복을 제외한 LENGTH 값의 개수
```