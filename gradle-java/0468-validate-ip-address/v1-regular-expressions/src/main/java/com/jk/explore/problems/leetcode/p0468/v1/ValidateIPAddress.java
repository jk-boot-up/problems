package com.jk.explore.problems.leetcode.p0468.v1;

import java.util.*;

public class ValidateIPAddress {

    private static final String V4 = "(25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)";
    private static final String V6 = "[0-9a-fA-F]{1,4}";

    public String validIPAddress(String queryIP) {
        if (queryIP.matches(V4 + "(\\." + V4 + "){3}")) return "IPv4";
        if (queryIP.matches(V6 + "(:" + V6 + "){7}")) return "IPv6";
        return "Neither";
    }
}
