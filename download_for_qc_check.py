import argparse
import subprocess
import os

def download_for_qc_run(
        localdir,
        topfolder,
        batch,
        plate_list,
        launch_marimo = False
):
    for plate in plate_list:
        s3_path = f"{topfolder}/broad/workspace/qc_reports/{batch}/".replace('//','/').replace('s3:/','s3://')
        cmd = ["aws", "s3", "sync", s3_path, 
               os.path.join(localdir, batch), "--exclude", "*", "--include", f"*{plate}*"]
        print(f"Now running cmd {' '.join(cmd)}")
        output = subprocess.run(cmd, capture_output=True, text=True)
        if output.stderr == "":
            print(f"Download for {batch} {plate} complete")
        else:
            print_cmd = " ".join(map(str, cmd))
            print(f"Download for {batch} {plate} did not complete. \n\n Error was {print_cmd}")

    if launch_marimo:
        launch_cmd = ["uvx", "marimo", "edit", "view_qc.py", "--sandbox", 
                      "--", "--plate", plate, "--local-folder", localdir]
        p = subprocess.Popen(launch_cmd)
        p.communicate()
    

#################################
# MAIN USER INTERACTION
#################################

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--localdir",
        dest="localdir",
        required=True,
        help="Path to download data (will go into per-plate subdirs)",
    )
    parser.add_argument(
        "--topfolder",
        dest="topfolder",
        required=True,
        help="S3 top-level path (above `broad`)",
    )
    parser.add_argument(
        "--batch",
        dest="batch",
        required=True,
        help="Batch name",
)
    parser.add_argument(
        "--plate-list",
        dest="plate_list",
        required=True,
        help="List of plates, space-separated, ala `--plate-list Plate1 Plate1`",
        nargs='+'
    )
    parser.add_argument(
        "--launch-marimo",
        action="store_true",
        dest="launch_marimo",
        help="Should the script launch a marimo notebook with values pre-filled after sync completes? If passing multiple plates, will use last"
    )
    args = parser.parse_args()
    download_for_qc_run(
        args.localdir,
        args.topfolder,
        args.batch,
        args.plate_list,
        args.launch_marimo
    )