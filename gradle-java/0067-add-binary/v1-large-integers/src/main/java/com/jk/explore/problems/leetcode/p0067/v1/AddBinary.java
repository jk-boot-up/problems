package com.jk.explore.problems.leetcode.p0067.v1;

import java.util.*;

public class AddBinary {

    public String addBinary(String a, String b) {
        return new java.math.BigInteger(a, 2).add(new java.math.BigInteger(b, 2)).toString(2);
    }
}
