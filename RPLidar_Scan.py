import matplotlib.pyplot as plot
import numpy as np
import time
import RPLFunctions as rpl
import argparse

plot.ion()

parser = argparse.ArgumentParser(description="run the lidar simulation")
parser.add_argument('--s', default='150')
args = parser.parse_args()

segthreshold = int(args.s)

print("Segmentation threshold =", segthreshold)
print("Mode simulation CSV")

colors = ['b','g','c','m','y','k']

while True:

    start_time = time.time()

    plot.figure(1)
    plot.clf()

    scanvals = rpl.getScan()

    x = (scanvals[:,2]) * (np.cos(np.deg2rad(scanvals[:,1])))
    y = (scanvals[:,2]) * (np.sin(np.deg2rad(scanvals[:,1])))

    scanvals = rpl.segment(scanvals, segthreshold)

    j = 0

    for i in range(int(scanvals[-1][3]) + 1):

        plot.scatter(
            x[(scanvals[:,3] == i)],
            y[(scanvals[:,3] == i)],
            marker='*',
            c=colors[j]
        )

        j += 1
        j %= len(colors)

    lines = np.empty([0,3])
    alldata = np.empty([0,3])

    for k in range(int(scanvals[-1][3]) + 1):

        if np.sum(scanvals[:,3] == k) > 10:

            xV = x[scanvals[:,3] == k]
            yV = y[scanvals[:,3] == k]

            seg = np.full_like(xV, k)

            data = np.column_stack((xV, yV, seg))

            try:

                line = rpl.getLine(data)[1]

                line = np.reshape(line, (1,2))

                line = np.column_stack(
                    (
                        line,
                        np.full((1,1), seg[0])
                    )
                )

                lines = np.vstack((lines, line))

                alldata = np.append(alldata, data, axis=0)

            except:
                pass

    if len(lines) > 0:

        segs = np.unique(lines[:,2])

        avglines = np.empty([0,3])

        for seg in segs:

            avg = np.average(
                lines[lines[:,2] == seg],
                axis=0
            )

            avglines = np.append(
                avglines,
                np.reshape(avg,(1,3)),
                axis=0
            )

        for i in range(len(avglines)):

            if np.any(alldata[:,2] == avglines[i,2]):

                idx = np.where(alldata[:,2] == avglines[i,2])[0]

                xmin = np.min(alldata[idx,0])
                xmax = np.max(alldata[idx,0])

                plot.plot(
                    [xmin, xmax],
                    np.polyval(
                        avglines[i,(0,1)],
                        [xmin, xmax]
                    ),
                    'r'
                )

    plot.axis('equal')
    plot.grid(True)

    plot.draw()

    print(
        "Loop time:",
        round(time.time() - start_time, 3),
        "seconds"
    )

    plot.pause(1)