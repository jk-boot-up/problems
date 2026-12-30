package com.jk.explore.problems.leetcode.p0679.v1;

import java.util.ArrayList;
import java.util.List;

public class TwentyFourGame {

    public boolean judgePoint24(int[] cards) {
        List<MyHashSet<Long>> values = new ArrayList<>(); // fraction p/q stored as p * 2^20 + q
        for (int set = 0; set < 16; set++) {
            MyHashSet<Long> out = new MyHashSet<>();
            values.add(out);
            if (Integer.bitCount(set) == 1) out.add(pack(cards[Integer.numberOfTrailingZeros(set)], 1));
            for (int a = set - 1 & set; a > 0; a = a - 1 & set) {
                for (long x : values.get(a)) {
                    for (long y : values.get(set ^ a)) {
                        long p = x >> 20, q = x & 0xFFFFF, r = y >> 20, s = y & 0xFFFFF;
                        out.add(pack(p * s + r * q, q * s));
                        out.add(pack(Math.abs(p * s - r * q), q * s));
                        out.add(pack(p * r, q * s));
                        if (r != 0) out.add(pack(p * s, q * r));
                    }
                }
            }
        }
        return values.get(15).contains(pack(24, 1));
    }

    private long pack(long p, long q) {
        long a = p, b = q;
        while (b != 0) {
            long t = a % b;
            a = b;
            b = t;
        }
        return (p / a << 20) + q / a;
    }
}
