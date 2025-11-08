# from moviepy.editor import VideoFileClip
 
# # DAV文件的路径
# dav_file_path = '/home/liuting/all_data/video/renbao/renbao1.dav'
# # 输出MP4文件的路径
# mp4_file_path = '/home/liuting/all_data/video/renbao/renbao1.mp4'
 
# # 加载DAV文件
# clip = VideoFileClip(dav_file_path)
# # 将视频保存为MP4格式
# clip.write_videofile(mp4_file_path, codec='libx264', audio_codec='aac')





import subprocess

def convert_dav_to_mp4(input_file, output_file):
    try:
        # 使用 ffmpeg 进行转换
        subprocess.run([
            'ffmpeg',
            '-i', input_file,
            '-c:v', 'libx264',  # 使用 H.264 编码器
            '-c:a', 'aac',     # 使用 AAC 编码器
            '-strict', 'experimental',
            output_file
        ], check=True)
        print(f"转换成功：{output_file}")
    except subprocess.CalledProcessError as e:
        print(f"转换失败：{e}")

if __name__ == "__main__":
    input_file = '/home/ubuntu/liuting/data/video/1121/ExternDisk-97_ch1_20241113173000_20241113180000.avi'  # 输入文件名
    output_file = '/home/ubuntu/liuting/data/video/1121/renbao_7.mp4'  # 输出文件名
    convert_dav_to_mp4(input_file, output_file)



