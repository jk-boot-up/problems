package com.jk.explore.problems.samples;

import com.jk.explore.problems.samples.kmp.KMPPatternSearcher;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

public class KMPPatternSearcherTest {

    private final KMPPatternSearcher cut = new KMPPatternSearcher();

    @Test
    public void findPatterns() {
        assertArrayEquals(new int[] {10}, cut.findPatterns("ABABDABACDABABCABAB", "ABABCABAB"));
        assertArrayEquals(new int[] {0, 1, 2}, cut.findPatterns("AAAA", "AA"));
        assertArrayEquals(new int[] {}, cut.findPatterns("ABC", "D"));
        assertNull(cut.findPatterns("", "A"));
    }

    @Test
    public void findLPSArray() {
        assertArrayEquals(new int[] {0, 0, 1, 2, 0, 1, 2, 3, 4}, cut.findLPSArray("ABABCABAB", 9));
    }
}
