record DiRem(long digit, long remain) {

}
class Solution {
    public String fractionToDecimal(int numerator, int denominator) {
        return sub((long) numerator, (long) denominator);
    }
    public String sub(long numerator, long denominator) {
        String sign = "";
        if(numerator >0 && denominator < 0 || numerator < 0 && denominator > 0) {
            sign = "-";
        }
        numerator = Math.abs(numerator);
        denominator = Math.abs(denominator);
        //System.out.println((numerator >0 && denominator < 0 || numerator < 0 && denominator > 0) + " " + sign + " sign");
        if(numerator % denominator == 0) {
            return sign + new Long(numerator / denominator).toString();
        }


        var digits = new ArrayList<Long>();
        long remainder = numerator % denominator;
        var remains = new ArrayList<Long>();
        Set<DiRem> found = new HashSet<>();
        String loop = "";
        while(true) {
            long next_d = remainder * 10l / denominator;
            remainder = remainder * 10l % denominator;
            //System.out.println(next_d + " " + remainder);
            if(found.contains(new DiRem(next_d, remainder))) {
                var temp = new ArrayList<Long>();
                int i = 0;
                for(;!(digits.get(i) == next_d && remains.get(i) == remainder);i++) {
                    temp.add(digits.get(i));
                }
                var loopBuilder = new StringBuilder();
                for(;i< digits.size();i++) {
                    loopBuilder.append(digits.get(i).toString());
                }
                digits = temp;
                loop = "(" + loopBuilder.toString() + ")";
                break;
            }
            digits.add(next_d);
            remains.add(remainder);
            found.add(new DiRem(next_d, remainder));
            if(remainder == 0) {
                break;
            }
        }
        StringBuilder sb = new StringBuilder(new Long(numerator / denominator).toString());
        sb.append(".");
        for(int i= 0;i<digits.size();i++) {
            sb.append(digits.get(i).toString());
        }
        return sign + sb + loop;
    }
