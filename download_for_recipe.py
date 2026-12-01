import argparse
import subprocess
import os

def download_for_recipe(
        localdir,
        topfolder,
        batch,
        plate_list,
):
    for plate in plate_list:
        top_folder_fixed = f"{topfolder}/broad".replace('//','/').replace('s3:/','s3://')
        locations_dict = {f"{top_folder_fixed}/images/{batch}/images_preprocessed/barcoding/{plate}/":[os.path.join(localdir, "images_preprocessed","barcoding",plate ),["--exclude", "*Cycle*tiff"]],
                          f"{top_folder_fixed}/workspace/analysis/{batch}/":[os.path.join(localdir,"analysis",batch),["--exclude", "*", "--include", f"{plate}*"]],
                          f"{top_folder_fixed}/workspace/load_data_csv/{batch}/":[os.path.join(localdir,"load_data_csv",batch),["--exclude", "*", "--include", f"{plate}*combined*"]]}
        for sync_path, cmds in locations_dict.items():
            cmd = ["aws", "s3", "sync", sync_path, 
                            cmds[0]]

            if type(cmds[1]) == list:
                cmd += cmds[1]

            print(f"Now running cmd {' '.join(cmd)}")
            output = subprocess.run(cmd, capture_output=True, text=True)
            if output.stderr == "":
                print(f"Download for {batch} {plate} complete")
            else:
                print_cmd = " ".join(map(str, cmd))
                print(f"Download for {batch} {plate} did not complete. \n\n Error was {print_cmd}")
    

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
    args = parser.parse_args()
    download_for_recipe(
        args.localdir,
        args.topfolder,
        args.batch,
        args.plate_list,
    )