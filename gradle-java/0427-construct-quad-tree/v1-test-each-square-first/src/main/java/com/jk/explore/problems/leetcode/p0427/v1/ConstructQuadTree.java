package com.jk.explore.problems.leetcode.p0427.v1;

import java.util.*;

public class ConstructQuadTree {

    public static class Node {
        public boolean val, isLeaf;
        public Node topLeft, topRight, bottomLeft, bottomRight;

        public Node(boolean val, boolean isLeaf) {
            this.val = val;
            this.isLeaf = isLeaf;
        }

        public Node(boolean val, boolean isLeaf, Node topLeft, Node topRight, Node bottomLeft, Node bottomRight) {
            this(val, isLeaf);
            this.topLeft = topLeft;
            this.topRight = topRight;
            this.bottomLeft = bottomLeft;
            this.bottomRight = bottomRight;
        }
    }

    public Node construct(int[][] grid) {
        return build(grid, 0, 0, grid.length);
    }

    private Node build(int[][] grid, int r, int c, int size) {
        if (uniform(grid, r, c, size)) return new Node(grid[r][c] == 1, true);
        int h = size / 2;
        return new Node(true, false, build(grid, r, c, h), build(grid, r, c + h, h),
                build(grid, r + h, c, h), build(grid, r + h, c + h, h));
    }

    private boolean uniform(int[][] grid, int r, int c, int size) {
        for (int i = r; i < r + size; i++) for (int j = c; j < c + size; j++) if (grid[i][j] != grid[r][c]) return false;
        return true;
    }
}
