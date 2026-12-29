package com.jk.explore.problems.leetcode.p2131.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PalindromeFromWordsTest {

    private final PalindromeFromWords solution = new PalindromeFromWords();

    @Test
    void examples() {
        assertEquals(6, solution.longestPalindrome(new String[]{"lc","cl","gg"}));
        assertEquals(8, solution.longestPalindrome(new String[]{"ab","ty","yt","lc","cl","ab"}));
        assertEquals(2, solution.longestPalindrome(new String[]{"cc","ll","xx"}));
        assertEquals(6, solution.longestPalindrome(new String[]{"aa","aa","aa"}));
        assertEquals(0, solution.longestPalindrome(new String[]{"ab","ab"}));
    }
}
