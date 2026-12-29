package com.jk.explore.problems.leetcode.p2468.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class SplitMessageTest {

    private final SplitMessage solution = new SplitMessage();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"short mess<1/2>","age<2/2>"}, solution.splitMessage("short message", 15));
        assertArrayEquals(new String[]{"thi<1/14>","s i<2/14>","s r<3/14>","eal<4/14>","ly <5/14>","a v<6/14>","ery<7/14>"," aw<8/14>","eso<9/14>","me<10/14>"," m<11/14>","es<12/14>","sa<13/14>","ge<14/14>"}, solution.splitMessage("this is really a very awesome message", 9));
        assertArrayEquals(new String[]{}, solution.splitMessage("abc", 5));
        assertArrayEquals(new String[]{"hi<1/1>"}, solution.splitMessage("hi", 7));
    }
}
