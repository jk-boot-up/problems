package com.jk.explore.problems;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

public class MergeSortedArraysTest {

    private final MergeSortedArrays cut = new MergeSortedArrays();

    @Test
    public void merge() {
        assertArrayEquals(new int[] {1, 2, 2, 3, 5, 6}, cut.merge(new int[] {1, 2, 3}, new int[] {2, 5, 6}));
        assertArrayEquals(new int[] {1, 2}, cut.merge(new int[] {}, new int[] {1, 2}));
        assertArrayEquals(new int[] {1, 2}, cut.merge(new int[] {1, 2}, new int[] {}));
        assertArrayEquals(new int[] {}, cut.merge(new int[] {}, new int[] {}));
        assertThrows(IllegalArgumentException.class, () -> cut.merge(null, new int[] {1}));
    }

    @Test
    public void mergeInPlace() {
        assertInPlace(new int[] {1, 2, 2, 3, 5, 6}, new int[] {1, 2, 3, 0, 0, 0}, 3, new int[] {2, 5, 6});
        assertInPlace(new int[] {1, 2, 4, 5}, new int[] {4, 5, 0, 0}, 2, new int[] {1, 2});
        assertInPlace(new int[] {1}, new int[] {0}, 0, new int[] {1});
        assertInPlace(new int[] {1}, new int[] {1}, 1, new int[] {});
        assertThrows(IllegalArgumentException.class, () -> cut.mergeInPlace(new int[] {1}, 1, new int[] {2}, 1));
    }

    private void assertInPlace(int[] expected, int[] a, int m, int[] b) {
        cut.mergeInPlace(a, m, b, b.length);
        assertArrayEquals(expected, a);
    }
}
