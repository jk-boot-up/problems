package com.jk.explore.problems.samples.substrings.level.one;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

public class LongestSubStringTest {

    @Test
    public void longest() {
        LongestSubString cut = new LongestSubString();
        assertEquals(3, cut.getLongestSubStringWithoutRepetitiveCharacter("abcabcbb"));
        assertEquals(1, cut.getLongestSubStringWithoutRepetitiveCharacter("bbbbb"));
        assertEquals(3, cut.getLongestSubStringWithoutRepetitiveCharacter("pwwkew"));
        assertEquals(0, cut.getLongestSubStringWithoutRepetitiveCharacter(""));
    }
}
