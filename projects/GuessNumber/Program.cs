using System;
using System.Drawing;
using System.Windows.Forms;

internal static class Program
{
    [STAThread]
    static void Main()
    {
        Application.EnableVisualStyles();
        Application.SetCompatibleTextRenderingDefault(false);

        var random = new Random();
        int secret = 0, attempts = 0;
        var blue = Color.FromArgb(37, 99, 235);
        var green = Color.FromArgb(21, 128, 61);
        using var form = new Form
        {
            Text = "\u041F\u043E\u0437\u043D\u0430\u0439 \u0447\u0438\u0441\u043B\u043E\u0442\u043E",
            Size = new Size(420, 460),
            StartPosition = FormStartPosition.CenterScreen,
            FormBorderStyle = FormBorderStyle.FixedSingle,
            MaximizeBox = false,
            BackColor = Color.FromArgb(15, 23, 42),
            ForeColor = Color.White,
            Font = new Font("Segoe UI", 12),
            AutoScaleMode = AutoScaleMode.None
        };

        int width = form.ClientSize.Width;
        Label AddLabel(string text, int top, int size, FontStyle style = FontStyle.Regular)
        {
            var label = new Label
            {
                Text = text, Top = top, Width = width, Height = 44,
                Font = new Font("Segoe UI", size, style),
                TextAlign = ContentAlignment.MiddleCenter
            };
            form.Controls.Add(label);
            return label;
        }

        Button AddButton(string text, int top, Color color)
        {
            var button = new Button
            {
                Text = text, Top = top, Left = (width - 200) / 2,
                Width = 200, Height = 42, BackColor = color,
                FlatStyle = FlatStyle.Flat, Cursor = Cursors.Hand
            };
            button.FlatAppearance.BorderSize = 0;
            form.Controls.Add(button);
            return button;
        }

        AddLabel(form.Text, 18, 22, FontStyle.Bold);
        AddLabel("\u0412\u044A\u0432\u0435\u0434\u0438 \u0447\u0438\u0441\u043B\u043E \u043E\u0442 1 \u0434\u043E 100", 69, 13);
        var input = new TextBox
        {
            Width = 200, Left = (width - 200) / 2, Top = 124,
            MaxLength = 3, TextAlign = HorizontalAlignment.Center,
            Font = new Font("Segoe UI", 16)
        };
        form.Controls.Add(input);
        var check = AddButton("\u041F\u0440\u043E\u0432\u0435\u0440\u0438", 176, blue);
        var hint = AddLabel("", 230, 15, FontStyle.Bold);
        var counter = AddLabel("", 278, 12);
        var reset = AddButton("\u041D\u043E\u0432\u0430 \u0438\u0433\u0440\u0430", 342, green);
        form.AcceptButton = check;

        void NewGame()
        {
            secret = random.Next(1, 101);
            attempts = 0;
            counter.Text = "\u041E\u043F\u0438\u0442\u0438: 0";
            hint.Text = "";
            input.Enabled = check.Enabled = true;
            input.Clear();
            input.Focus();
        }

        check.Click += (sender, e) =>
        {
            if (!int.TryParse(input.Text, out int guess) || guess < 1 || guess > 100)
            {
                hint.Text = "\u041D\u0435\u0432\u0430\u043B\u0438\u0434\u043D\u043E \u0447\u0438\u0441\u043B\u043E!";
                hint.ForeColor = Color.Salmon;
                input.Focus();
                input.SelectAll();
                return;
            }

            attempts++;
            counter.Text = "\u041E\u043F\u0438\u0442\u0438: " + attempts;
            if (guess == secret)
            {
                hint.Text = "\u0411\u0440\u0430\u0432\u043E! \u041F\u043E\u0437\u043D\u0430!";
                hint.ForeColor = Color.LightGreen;
                input.Enabled = check.Enabled = false;
                reset.Focus();
                return;
            }

            hint.Text = guess < secret ? "\u2191 \u041F\u043E-\u0433\u043E\u043B\u044F\u043C\u043E!" : "\u2193 \u041F\u043E-\u043C\u0430\u043B\u043A\u043E!";
            hint.ForeColor = guess < secret ? Color.Orange : Color.DeepSkyBlue;
            input.Focus();
            input.SelectAll();
        };

        reset.Click += (sender, e) => NewGame();
        form.Shown += (sender, e) => NewGame();
        Application.Run(form);
    }
}
