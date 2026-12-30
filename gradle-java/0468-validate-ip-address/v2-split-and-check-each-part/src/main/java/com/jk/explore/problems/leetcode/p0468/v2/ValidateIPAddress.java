package com.jk.explore.problems.leetcode.p0468.v2;

import java.util.Arrays;

public class ValidateIPAddress {

    public String validIPAddress(String queryIP) {
        String[] v4 = queryIP.split("\\.", -1), v6 = queryIP.split(":", -1);
        if (v4.length == 4 && Arrays.stream(v4).allMatch(this::isV4Part)) return "IPv4";
        if (v6.length == 8 && Arrays.stream(v6).allMatch(this::isV6Part)) return "IPv6";
        return "Neither";
    }

    private boolean isV4Part(String p) {
        if (p.isEmpty() || p.length() > 3 || p.length() > 1 && p.charAt(0) == '0') return false;
        int value = 0;
        for (char c : p.toCharArray()) {
            if (c < '0' || c > '9') return false;
            value = value * 10 + c - '0';
        }
        return value <= 255;
    }

    private boolean isV6Part(String p) {
        if (p.isEmpty() || p.length() > 4) return false;
        for (char c : p.toCharArray()) if (Character.digit(c, 16) < 0) return false;
        return true;
    }
}
