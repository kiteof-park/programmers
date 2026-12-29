## NOT IN()과  != 

비교할 값이 하나인 경우 `NOT IN`과 `!=`은 같은 결과를 낸다.  
차이는 **여러 값을 제외할 때** 드러난다.

#### ✨ [참고]
두 방식 모두 `NULL`인 행은 조회하지 않는다.

### NOT IN
```sql
WHERE INTAKE_CONDITION NOT IN('Aged', 'Sick')
```

### !=
```sql
WHERE INTAKE_CONDITION != 'Aged'
AND INTAKE_CONDITION != 'Sick'
```

