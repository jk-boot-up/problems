package com.jk.explore.problems.leetcode.p0401.v1;

import java.util.ArrayList;
import java.util.List;

public class BinaryWatch {

    private static final int[] LAMPS = {8, 4, 2, 1, 32, 16, 8, 4, 2, 1};

    public List<String> readBinaryWatch(int turnedOn) {
        List<String> out = new ArrayList<>();
        choose(0, turnedOn, 0, 0, out);
        return out;
    }

    private void choose(int from, int left, int hour, int minute, List<String> out) {
        if (hour > 11 || minute > 59) return;
        if (left == 0) {
            out.add(String.format("%d:%02d", hour, minute));
            return;
        }
        for (int i = from; i < LAMPS.length; i++) {
            if (i < 4) choose(i + 1, left - 1, hour + LAMPS[i], minute, out);
            else choose(i + 1, left - 1, hour, minute + LAMPS[i], out);
        }
    }
}
