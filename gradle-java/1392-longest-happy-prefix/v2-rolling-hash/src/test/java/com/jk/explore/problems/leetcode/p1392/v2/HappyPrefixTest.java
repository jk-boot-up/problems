package com.jk.explore.problems.leetcode.p1392.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class HappyPrefixTest {

    private final HappyPrefix solution = new HappyPrefix();

    @Test
    void examples() {
        assertEquals("l", solution.longestPrefix("level"));
        assertEquals("abab", solution.longestPrefix("ababab"));
        assertEquals("", solution.longestPrefix("a"));
        assertEquals("aabaa", solution.longestPrefix("aabaabaa"));
    }
}
