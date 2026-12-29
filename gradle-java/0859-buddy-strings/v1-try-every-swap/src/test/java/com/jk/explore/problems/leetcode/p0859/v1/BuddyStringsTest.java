package com.jk.explore.problems.leetcode.p0859.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BuddyStringsTest {

    private final BuddyStrings solution = new BuddyStrings();

    @Test
    void examples() {
        assertTrue(solution.buddyStrings("ab", "ba"));
        assertFalse(solution.buddyStrings("ab", "ab"));
        assertTrue(solution.buddyStrings("aa", "aa"));
        assertFalse(solution.buddyStrings("abc", "abd"));
        assertFalse(solution.buddyStrings("abcd", "badc"));
        assertFalse(solution.buddyStrings("a", "ab"));
    }
}
