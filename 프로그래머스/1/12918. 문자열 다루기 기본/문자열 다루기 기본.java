class Solution {
    public boolean solution(String s) {
        int length = s.length();
        
        // 1. 문자열 길이가 4또는 6인지 확인한다
        if(length == 4 || length == 6){
            // 2. 숫자로만 구성되어있는지 확인한다.
                // 문자열 s를 문자배열로 바꾸고 for문을 돌면서 숫자인지 확인한다?
            char[] chArr = s.toCharArray();
            for(int i = 0; i < chArr.length; i++){
                if(Character.isLetter(chArr[i])){
                    return false;
                }
            }
            return true;
        }
        else{
            return false;
        }
    }
}