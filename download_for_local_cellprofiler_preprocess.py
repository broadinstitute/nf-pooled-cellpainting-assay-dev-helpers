import argparse
import subprocess
import os

def download_for_preprocess_qc(
        localdir,
        topfolder,
        batch,
        plate_list,
        well_list
):
    for plate in plate_list:
        s3_path = f"{topfolder}/broad/images/{batch}/images_aligned_cropped/barcoding/{plate}".replace('//','/').replace('s3:/','s3://')
        cmd = ["aws", "s3", "sync", s3_path, 
                           os.path.join(localdir,plate), "--exclude", "*"]
        for well in well_list:
            cmd += ["--include", f"*{well}*"]
        print(f"Now running cmd {' '.join(cmd)}")
        output = subprocess.run(cmd, capture_output=True, text=True)
        if output.stderr == "":
            print(f"Download for {batch} {plate} {well_list} complete")
        else:
            print_cmd = " ".join(map(str, cmd))
            print(f"Download for {batch} {plate} {well_list} did not complete. \n\n Error was {print_cmd}")
    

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
        "--well-list",
        dest="well_list",
        required=True,
        help="List of plates, space-separated, ala `--well-list A01 B02`",
        nargs='+'
    )
    args = parser.parse_args()
    download_for_preprocess_qc(
        args.localdir,
        args.topfolder,
        args.batch,
        args.plate_list,
        args.well_list,
    )