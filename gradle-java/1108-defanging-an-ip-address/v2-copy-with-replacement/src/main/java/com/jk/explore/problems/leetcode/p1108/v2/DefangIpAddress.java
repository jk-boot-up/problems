package com.jk.explore.problems.leetcode.p1108.v2;

import java.util.*;

public class DefangIpAddress {

    public String defangIPaddr(String address) {
        StringBuilder out = new StringBuilder();
        for (char c : address.toCharArray()) {
            if (c == '.') out.append("[.]");
            else out.append(c);
        }
        return out.toString();
    }
}
