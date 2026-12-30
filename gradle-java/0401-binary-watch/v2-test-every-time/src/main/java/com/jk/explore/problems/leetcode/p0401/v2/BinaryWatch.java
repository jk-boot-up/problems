package com.jk.explore.problems.leetcode.p0401.v2;

import java.util.ArrayList;
import java.util.List;

public class BinaryWatch {

    public List<String> readBinaryWatch(int turnedOn) {
        List<String> out = new ArrayList<>();
        for (int h = 0; h < 12; h++)
            for (int m = 0; m < 60; m++) if (Integer.bitCount(h) + Integer.bitCount(m) == turnedOn) out.add(h + (m < 10 ? ":0" : ":") + m);
        return out;
    }
}
