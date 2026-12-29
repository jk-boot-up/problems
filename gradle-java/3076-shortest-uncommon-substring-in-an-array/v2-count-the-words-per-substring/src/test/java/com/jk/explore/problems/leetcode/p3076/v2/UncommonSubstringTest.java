package com.jk.explore.problems.leetcode.p3076.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class UncommonSubstringTest {

    private final UncommonSubstring solution = new UncommonSubstring();

    @Test
    void examples() {
        assertArrayEquals(new String[]{"ab","","ba",""}, solution.shortestSubstrings(new String[]{"cab","ad","bad","c"}));
        assertArrayEquals(new String[]{"","","abcd"}, solution.shortestSubstrings(new String[]{"abc","bcd","abcd"}));
        assertArrayEquals(new String[]{"aa","b"}, solution.shortestSubstrings(new String[]{"aa","ab"}));
    }
}
