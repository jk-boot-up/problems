package com.jk.explore.problems.leetcode.p1048.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongestStringChainTest {

    private final LongestStringChain solution = new LongestStringChain();

    @Test
    void examples() {
        assertEquals(4, solution.longestStrChain(new String[]{"a","b","ba","bca","bda","bdca"}));
        assertEquals(5, solution.longestStrChain(new String[]{"xbc","pcxbcf","xb","cxbc","pcxbc"}));
        assertEquals(1, solution.longestStrChain(new String[]{"abcd","dbqca"}));
    }
}
