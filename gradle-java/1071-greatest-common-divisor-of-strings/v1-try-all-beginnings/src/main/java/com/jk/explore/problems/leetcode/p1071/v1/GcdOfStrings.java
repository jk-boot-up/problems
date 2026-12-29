package com.jk.explore.problems.leetcode.p1071.v1;

import java.util.*;

public class GcdOfStrings {

    public String gcdOfStrings(String str1, String str2) {
        for (int length = Math.min(str1.length(), str2.length()); length > 0; length--) {
            String part = str1.substring(0, length);
            if (divides(part, str1) && divides(part, str2)) return part;
        }
        return "";
    }

    private boolean divides(String part, String text) {
        return text.length() % part.length() == 0 && part.repeat(text.length() / part.length()).equals(text);
    }
}
