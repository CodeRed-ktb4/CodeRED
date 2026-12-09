#include <iostream>
#include <queue>

const int MAX_WIDTH = 100;
const int MAX_HEIGHT = 100;

struct coord {
    const int x;
    const int y;
};

const int dx[] = { 0, 1, 0, -1 };
const int dy[] = { 1, 0, -1, 0 };

int main(void) {
    std::ios_base::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int width, height;
    std::cin >> height >> width;

    int map[MAX_HEIGHT][MAX_WIDTH] = {};
    bool visited[MAX_HEIGHT][MAX_WIDTH] = {};

    for (int y = 0; y < height; y++) {
        for (int x = 0; x < width; x++) {
            std::cin >> map[y][x];
            map[y][x] *= 2;
        }
    }

    std::queue<coord> queue;
    queue.push({ 0, 0 });
    visited[0][0] = true;

    int t = 0;

    while (!queue.empty()) {
        std::queue<coord> next_queue;

        while (!queue.empty()) {
            auto [ x, y ] = queue.front();
            queue.pop();

            for (int i = 0; i < 4; i++) {
                int xi = x + dx[i];
                int yi = y + dy[i];

                if (xi < 0 || xi >= width ||
                    yi < 0 || yi >= height) {
                    continue;
                }

                if (visited[yi][xi]) {
                    continue;
                }

                if (map[yi][xi] == 0) {
                    visited[yi][xi] = true;
                    queue.push({ xi, yi });
                } else if (--map[yi][xi] == 0) {
                    visited[yi][xi] = true;
                    next_queue.push({ xi, yi });
                }
            }
        }

        queue.swap(next_queue);

        if (!queue.empty()) {
            t++;
        }
    }

    std::cout << t;

    return 0;
}
